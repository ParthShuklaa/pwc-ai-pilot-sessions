"""The behaviours the Day 3 demos teach, as tests. Mock mode, no keys."""
import json
import sqlite3

from langchain_core.messages import HumanMessage
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.types import Command

from agent_core.graph import build_graph
from agent_core.tools import TOOLS_BY_NAME


def start(graph, invoice, thread="t1"):
    config = {"configurable": {"thread_id": thread}}
    graph.invoke({"messages": [HumanMessage(f"Check invoice {invoice} against its contract")],
                  "user_id": "asha", "role": "analyst", "run_id": thread}, config)
    return config


def audit_events(graph, config):
    return [r["event"] for r in graph.get_state(config).values.get("audit", [])]


def test_clean_invoice_finishes_without_approval():
    g = build_graph(checkpointer=InMemorySaver())
    config = start(g, "INV-1041")
    snap = g.get_state(config)
    assert not snap.next  # finished, never paused
    assert "No exception needed" in snap.values["messages"][-1].content


def test_risky_tool_pauses_for_a_manager():
    g = build_graph(checkpointer=InMemorySaver())
    config = start(g, "INV-1043")
    snap = g.get_state(config)
    assert snap.next == ("approval",)
    pending = snap.tasks[0].interrupts[0].value
    assert pending["action"] == "create_exception_ticket"
    assert pending["needs_role"] == ["manager"]
    assert "create_exception_ticket" not in [r.get("tool") for r in snap.values["audit"]]  # nothing written yet


def test_manager_approval_resumes_and_raises_one_ticket():
    g = build_graph(checkpointer=InMemorySaver())
    config = start(g, "INV-1043")
    g.invoke(Command(resume={"decision": "approve", "approver": "meera", "role": "manager"}), config)
    final = g.get_state(config).values["messages"][-1].content
    assert "Ticket EXC-0001 raised" in final
    assert audit_events(g, config).count("approval_decision") == 1


def test_analyst_cannot_approve_inside_the_graph():
    """Defence in depth: even if Express let it through, the approval node refuses."""
    g = build_graph(checkpointer=InMemorySaver())
    config = start(g, "INV-1043")
    g.invoke(Command(resume={"decision": "approve", "approver": "ravi", "role": "analyst"}), config)
    values = g.get_state(config).values
    assert values["approval"]["approved"] is False
    assert "not allowed to approve" in values["approval"]["reason"]
    assert "Ticket" not in values["messages"][-1].content or "not raised" in values["messages"][-1].content


def test_manager_reject_raises_no_ticket():
    g = build_graph(checkpointer=InMemorySaver())
    config = start(g, "INV-1043")
    g.invoke(Command(resume={"decision": "reject", "approver": "meera", "role": "manager", "note": "vendor credit agreed"}), config)
    assert "not raised" in g.get_state(config).values["messages"][-1].content


def test_write_tool_is_idempotent():
    args = {"invoice_id": "INV-1043", "reason": "INV-1043 breaks C-203 on: units", "severity": "high"}
    first = json.loads(TOOLS_BY_NAME["create_exception_ticket"].invoke(args))
    second = json.loads(TOOLS_BY_NAME["create_exception_ticket"].invoke(args))
    assert first["ticket_id"] == second["ticket_id"] == "EXC-0001"
    assert second["duplicate"] is True


def test_bad_tool_input_comes_back_as_data():
    """A schema error is returned to the model as JSON; the graph never crashes."""
    from agent_core.graph import _run_tool_calls
    calls = [{"name": "get_invoice", "args": {"invoice_id": "1043"}, "id": "call_1"},
             {"name": "no_such_tool", "args": {}, "id": "call_2"}]
    msgs = _run_tool_calls({"run_id": "t", "user_id": "asha", "role": "analyst"}, calls)["messages"]
    bad_args, unknown = (json.loads(m.content) for m in msgs)
    assert bad_args == {"ok": False, "error": "INVALID_ARGS", "message": bad_args["message"]}
    assert "INV-" in bad_args["message"]
    assert unknown["error"] == "TOOL_FAILED"


def test_checkpoint_survives_a_restart(tmp_path):
    """A paused run, a new process (new graph object), the same thread id: it resumes."""
    db = tmp_path / "cp.db"
    g1 = build_graph(checkpointer=SqliteSaver(sqlite3.connect(db, check_same_thread=False)))
    config = start(g1, "INV-1043", thread="restart-1")
    reads_before = [r.get("tool") for r in g1.get_state(config).values["audit"] if r["event"] == "tool_call"]

    g2 = build_graph(checkpointer=SqliteSaver(sqlite3.connect(db, check_same_thread=False)))
    assert g2.get_state(config).next == ("approval",)
    g2.invoke(Command(resume={"decision": "approve", "approver": "meera", "role": "manager"}), config)
    tools_run = [r.get("tool") for r in g2.get_state(config).values["audit"] if r["event"] == "tool_call"]
    assert tools_run == reads_before + ["create_exception_ticket"]  # no read tool ran twice
    assert "EXC-0001" in g2.get_state(config).values["messages"][-1].content


def test_every_step_is_audited():
    g = build_graph(checkpointer=InMemorySaver())
    config = start(g, "INV-1043")
    g.invoke(Command(resume={"decision": "approve", "approver": "meera", "role": "manager"}), config)
    events = audit_events(g, config)
    assert events.count("tool_call") == 4
    assert events.count("model_call") >= 4
    assert "approval_decision" in events
