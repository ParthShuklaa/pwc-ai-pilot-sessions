# PwC Full-Stack AI Pilot: session materials

Slides, notebooks and reference sheets for each day of the pilot, shared by your trainer, Parth Shukla.

Your own code lives in your private repo (`pwc-<your-id>`), created from the course starter. This repo holds the learning material only: read it, download it, or open the notebooks in Colab.

## Days

| Day | Topic | Materials | Status |
| --- | --- | --- | --- |
| 2 | Core AI, SLMs and vLLM | [Folder](day-02-core-ai-slms-vllm/) · [Deck (PDF)](day-02-core-ai-slms-vllm/Day02_Core_AI_SLMs_vLLM.pdf) · [Notebook in Colab](https://colab.research.google.com/github/ParthShuklaa/pwc-ai-pilot-sessions/blob/main/day-02-core-ai-slms-vllm/day2_concepts.ipynb) | Available |
| 3 | Custom agents with LangGraph, approval and RBAC | [Folder](day-03-custom-agents/) · [Implementation steps](day-03-custom-agents/IMPLEMENTATION_STEPS.md) · [Notebook 1 in Colab](https://colab.research.google.com/github/ParthShuklaa/pwc-ai-pilot-sessions/blob/main/day-03-custom-agents/notebooks/Day3_NB1_Agent_Fundamentals.ipynb) · [Demo pack (zip)](day-03-custom-agents/Day3_Custom_Agents_Demo_Pack.zip) · [Diagrams](day-03-custom-agents/diagrams/) | Available |
| 4 | Tracing, evaluation and guardrails | [Folder](day-04-tracing-evaluation-guardrails/) | Added before the session |
| 5 | Multi-agent orchestration and deployment | [Folder](day-05-multi-agent-deployment/) | Added before the session |
| 6 | Capstone | [Folder](day-06-capstone/) | Added before the session |

## How to use this repo

- **Before a session:** read that day's `glossary.md` (10 minutes).
- **During a session:** follow the deck (PDF) and run the demos from your own repo, as the day's README shows.
- **After a session:** re-run the Colab notebook on your own project and use the "Check yourself" slides to test yourself.
- **Stuck in the lab:** see that day's `troubleshooting.md` first.

Get updates with `git pull`, or use the green **Code → Download ZIP** button.

## The system you build all week

```
React  →  Express (JWT, RBAC, audit log)  →  Python agent service  →  Models (Azure OpenAI, SLM on vLLM)
```

Your React and Express app owns the product. The only Python is the agent service, which your app calls through four fixed endpoints.

---
© Parth Shukla. Shared for pilot participants.
