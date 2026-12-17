# Day 3 · Building custom agents (LangGraph, LangChain) · demo pack

Reference project: **Invoice Compliance Agent**. An Analyst asks the agent to check an invoice;
the agent reads the invoice, finds the contract, compares terms and, if something is wrong,
asks to raise an exception ticket. The ticket is a **write**, so the run pauses until a **Manager** approves.

Everything runs in **mock mode** first: no API keys, the same result for every learner.
Set `MODE=live` in `.env` (see `.env.example`) to use Azure OpenAI with the same code.

## Setup (once, 3 minutes)

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate      macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
cd node_bridge && npm install && cd ..     # only for the MERN bridge demos
```

## Demos, in session order

| Slide topic | Demo | Command |
| --- | --- | --- |
| Agent fundamentals | 0 · chain vs ReAct loop | `python demo0_chain_vs_agent.py` |
| LangGraph core + tools done right | 6 · reference agent | `python demo6_reference_agent.py` |
| Backend walkthrough | 7 · state, tool-call JSON, checkpoints | `python demo7_backend_walkthrough.py INV-1043` |
| Human approval and RBAC | 8 · pause, 403, approve, audit, kill and resume | see below |
| The 4 endpoints | service + test | `python test_service.py` or `uvicorn service:app --port 8001` |
| MERN bridge | Express route + LangGraph.js | `cd node_bridge && npm run graph:js` |

### Demo 8 in one go

```bash
./run_demo8.sh            # Linux, macOS, Git Bash
.\run_demo8.ps1           # Windows PowerShell
```

Both print the pause, the analyst's 403, the manager's approval and the audit rows. Run the steps one by one first in class.

### Demo 8 step by step

```bash
python demo8_approval_rbac.py reset
python demo8_approval_rbac.py start --invoice INV-1043 --user asha        # pauses, prints the thread id
python demo8_approval_rbac.py pending                                      # the Manager queue
python demo8_approval_rbac.py decide --thread <id> --as ravi  --role analyst --decision approve   # 403
python demo8_approval_rbac.py decide --thread <id> --as meera --role manager --decision approve   # resumes
python demo8_approval_rbac.py audit --thread <id>

# kill and resume
python demo8_approval_rbac.py start --invoice INV-1044 --kill-after compare_terms
python demo8_approval_rbac.py resume --thread <id>                          # no tool runs twice
```

### Express to agent, end to end

```bash
uvicorn service:app --port 8001                 # terminal 1
cd node_bridge && npm run bridge:express        # terminal 2 (port 4000)
curl -X POST localhost:4000/api/runs -H "content-type: application/json" \
     -d '{"question":"Check invoice INV-1043 against its contract"}'
curl -N localhost:4000/api/runs/<run_id>/stream
curl -X POST localhost:4000/api/runs/<run_id>/approve -H "x-user: meera" -H "x-role: manager" \
     -H "content-type: application/json" -d '{"decision":"approve"}'
curl -N localhost:4000/api/runs/<run_id>/stream
```

## Settings (.env)

Copy `.env.example` to `.env`. It is read automatically (`agent_core/config.py`, no extra package).
Values already set in the environment win over the file.

| Setting | Mock | Live |
| --- | --- | --- |
| `MODE` | `mock` (default) | `live` |
| `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY` | not needed | required; the run stops with a message naming any missing one |
| `AZURE_OPENAI_DEPLOYMENT`, `AZURE_OPENAI_API_VERSION` | not needed | optional (`gpt-4o-mini`, `2024-10-21`) |

Live mode also needs `pip install langchain-openai`.

## Tests

```bash
pip install -r requirements-dev.txt
python -m pytest -q tests
```

14 tests cover what the demos teach: the pause before the write, manager approve and reject, the analyst refused inside the graph,
one ticket on a repeat approve, bad tool input returned as data, a checkpoint surviving a restart with no tool run twice,
the audit rows, and the settings checks. GitHub Actions runs them, every demo, both Demo 8 scripts and LangGraph.js on Linux and Windows.

## Diagrams

`python export_mermaid.py` draws the graph from the real code into `day3_graph.md`.
The `diagrams/` folder holds 13 reference diagrams (architecture, agent graph, run sequence, run states, RBAC, kill and resume and more);
open `diagrams/README.md` in VS Code and press Ctrl+K V.

## What is in the pack

```
agent_core/
  config.py     reads .env, checks MODE and the live-mode settings with clear errors
  tools.py      4 tools with Pydantic schemas, error returns, idempotent write; RISKY_TOOLS
  llm.py        mock tool-calling model (default) or Azure OpenAI (MODE=live)
  graph.py      StateGraph: agent, tools, approval (interrupt), risky_tools; reducers; audit rows
data/invoice_compliance.json   3 contracts, 4 invoices (INV-1041 and INV-1042 clean, 1043 and 1044 not)
demo0_chain_vs_agent.py        chain vs hand-written ReAct loop
demo6_reference_agent.py       the graph, three runs, tool validation and idempotency
demo7_backend_walkthrough.py   one run node by node, tool-call JSON, checkpoint history
demo8_approval_rbac.py         approval queue, RBAC, audit log, kill and resume (SQLite checkpoints)
service.py / test_service.py   the 4 fixed endpoints with server-sent events
node_bridge/                   Express approvals router (RBAC + Mongo audit) and the graph in LangGraph.js
run_demo8.sh / run_demo8.ps1   Demo 8 in one go
export_mermaid.py              the graph as Mermaid, from the code
tests/                         14 pytest tests (pip install -r requirements-dev.txt)
notebooks/                     the 4 Colab notebooks (upload in Colab: File, Open notebook, Upload)
diagrams/                      13 Mermaid diagrams (README.md, src/*.mmd)
DAY3_LAB.md                    the lab, step by step
TROUBLESHOOTING.md             fixes for common problems
```

Values you are expected to change are marked `# CHANGE` (Python) or `// CHANGE` (JavaScript).
