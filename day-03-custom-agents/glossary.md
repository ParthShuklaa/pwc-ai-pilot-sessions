# Day 3 glossary (read before the session, 10 minutes)

| Term | Meaning | Where you meet it |
| --- | --- | --- |
| Agent | A model in a loop that picks its own next tool until the job is done | `app/agent_graph.py` |
| Chain | Fixed steps in a fixed order (Day 2) | `app/chain.py` |
| ReAct | Reason (pick a tool), Act (run it), Observe (read the result), repeat | NB1, Demo 0 |
| Tool | A function the model can ask to run: name, description, input schema | `projects/<id>/tools.py` |
| Tool call | The JSON the model returns to ask for a tool: name, args, id | Trace steps, `tool_calls` |
| ToolMessage | The tool's result sent back to the model with the same tool_call_id | `agent_graph.py` |
| Structured output | Asking the model for an object that matches a schema | NB1 section 3 |
| Pydantic | Python data validation; like zod in Express | `args_schema=` on each tool |
| Errors as data | Tools return `{"ok": false, ...}` instead of crashing, so the model can recover | `toolkit.error()` |
| Idempotent | The same request twice has the same effect as once (one ticket, not two) | `toolkit.record_action()` |
| LangGraph | Library for agents as graphs with state, checkpoints and interrupts | `agent_graph.py` |
| State | The typed dict every node reads and updates | `AgentState` |
| Node | A function that takes state and returns only what it changed | `agent`, `tools`, `approval`, `risky_tools` |
| Edge | A fixed "go here next" | `add_edge("tools", "agent")` |
| Conditional edge | A function that reads state and picks the next node | `route_after_agent` |
| Reducer | How an update merges into state (append instead of overwrite) | `add_messages`, `operator.add` |
| Checkpointer | Saves state after every step, per thread | SQLite: `agent-service/.data/checkpoints.db` |
| thread_id | The id of one run's saved history; here it equals run_id | `config["configurable"]["thread_id"]` |
| interrupt() | Pauses a run and sends a payload to a human | `approval` node |
| Command(resume=...) | Resumes a paused run with the human's decision | `POST /runs/{id}/approve` |
| Human-in-the-loop | A person approves or rejects before a risky action runs | Manager queue |
| Risky action | The one write tool that needs a manager | `risky_action` in `project.yaml` |
| RBAC | Role-based access control: what each role may do | `requireRole('manager')` in Express |
| Defence in depth | Checking the role in Express and again in the agent | `approval` node |
| Audit log | Append-only record of every model call, tool call and decision | `agent-service/.data/audit.jsonl` |
| Time travel | Re-running from an earlier checkpoint | NB3 section 4 |
| LangGraph.js | The same library in JavaScript | `demos/day3/node_bridge/` |
