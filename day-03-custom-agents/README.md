# Day 3 · Custom agents with LangGraph, approval and RBAC

[![Day 3 demo pack](https://github.com/ParthShuklaa/pwc-ai-pilot-sessions/actions/workflows/day3-demo-pack.yml/badge.svg)](https://github.com/ParthShuklaa/pwc-ai-pilot-sessions/actions/workflows/day3-demo-pack.yml)

**By the end of the day:** your agent uses your project's tools, pauses before the risky action, and only a manager can resume it. Every step is in the audit log, and you can walk through one run node by node.

| File | What it is |
| --- | --- |
| [IMPLEMENTATION_STEPS.md](IMPLEMENTATION_STEPS.md) | **Start here.** What to do in your repo, step by step, in deck order |
| [notebooks/](notebooks/) | 4 Colab notebooks, CPU runtime, no keys (links below) |
| [Day3_Custom_Agents_Demo_Pack.zip](Day3_Custom_Agents_Demo_Pack.zip) | The classroom demos: Demos 0, 6, 7, 8, the 4-endpoint service, the Express route and LangGraph.js |
| [diagrams/](diagrams/) | **13 reference diagrams**: architecture, agent graph, run sequence, run states, RBAC, kill and resume, schemas and more (Mermaid, PNG, SVG) |
| [demo-pack/](demo-pack/) | The zip's source, with 14 tests and one-go Demo 8 scripts |
| [glossary.md](glossary.md) | Terms you'll hear today |
| [troubleshooting.md](troubleshooting.md) | Fixes for common lab problems |

## Colab notebooks

| # | Notebook | Deck section | Open |
| --- | --- | --- | --- |
| 1 | Agent fundamentals: tool-call JSON, structured output, chain vs ReAct | Agent fundamentals | [Open in Colab](https://colab.research.google.com/github/ParthShuklaa/pwc-ai-pilot-sessions/blob/main/day-03-custom-agents/notebooks/Day3_NB1_Agent_Fundamentals.ipynb) |
| 2 | LangGraph core and tools done right: state, reducers, conditional edges, Pydantic tools | LangGraph core, Tools | [Open in Colab](https://colab.research.google.com/github/ParthShuklaa/pwc-ai-pilot-sessions/blob/main/day-03-custom-agents/notebooks/Day3_NB2_LangGraph_Core_and_Tools.ipynb) |
| 3 | Backend walkthrough: stream updates, state, checkpoints, time travel | Backend walkthrough | [Open in Colab](https://colab.research.google.com/github/ParthShuklaa/pwc-ai-pilot-sessions/blob/main/day-03-custom-agents/notebooks/Day3_NB3_Backend_Walkthrough.ipynb) |
| 4 | Human approval, RBAC, audit, kill and resume | Approval and RBAC | [Open in Colab](https://colab.research.google.com/github/ParthShuklaa/pwc-ai-pilot-sessions/blob/main/day-03-custom-agents/notebooks/Day3_NB4_Human_Approval_RBAC_Audit.ipynb) |

Run each with **Runtime → Run all** (about 40 seconds). Set `MODE = "live"` in the second cell to use Azure OpenAI with keys stored in Colab Secrets.

## Demo pack (zip)

```bash
unzip Day3_Custom_Agents_Demo_Pack.zip && cd Day3_Custom_Agents_Demo_Pack
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python demo0_chain_vs_agent.py                         # chain vs ReAct loop
python demo6_reference_agent.py                        # the reference agent's graph and 3 runs
python demo7_backend_walkthrough.py INV-1043           # state, tool-call JSON, checkpoints
python demo8_approval_rbac.py start                    # then pending / decide / audit (see README inside)
python test_service.py                                 # the 4 endpoints, including the 403
./run_demo8.sh                                         # Demo 8 in one go (Windows: .\run_demo8.ps1)
python -m pytest -q tests                              # 14 tests (pip install -r requirements-dev.txt)
```

The zip is built from [demo-pack/](demo-pack/), [notebooks/](notebooks/) and [diagrams/](diagrams/) with `python build_demo_zip.py`.

## The agent at a glance

```mermaid
flowchart TD
    S([START]) --> A[agent<br/>model plans next step]
    A -->|read tool asked| T[tools<br/>get_invoice, search_contracts, compare_terms]
    T --> A
    A -->|risky tool asked| P{{approval<br/>interrupt: run pauses}}
    P -->|Manager approves| R[risky_tools<br/>create_exception_ticket]
    P -->|rejected or wrong role| A
    R --> A
    A -->|no more tools| E([END: answer])
```

More in [diagrams/README.md](diagrams/README.md).

## Topics and timings

| Time | Topic | Demo | Notebook |
| --- | --- | --- | --- |
| 0:00 | Day 2 fixes | | |
| 0:15 | Agent fundamentals | Demo 0 | NB1 |
| 0:55 | LangGraph core | Demo 6 | NB2 |
| 1:40 | Tools done right | Demo 6 | NB2 |
| 2:10 | Backend walkthrough | Demo 7 | NB3 |
| 2:35 | Human approval and RBAC | Demo 8 | NB4 |
| 3:15 | LangChain vs LangGraph | LangGraph.js | |
| 3:35 | Lab, then wrap-up | | |

## Lab and submission

Follow [IMPLEMENTATION_STEPS.md](IMPLEMENTATION_STEPS.md) (the same steps are in `docs/DAY3_LAB.md` in your repo after you merge `day3`). Push and tag `day3-submit` by 5:00 pm.
