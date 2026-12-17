"""Draw the Day 3 agent graph as Mermaid, straight from the real LangGraph code.

Run from the demo pack's top folder (with .venv active):
    python export_mermaid.py
Then open day3_graph.md in VS Code and press Ctrl+Shift+V.
"""
from pathlib import Path

from langgraph.checkpoint.memory import InMemorySaver

from agent_core.graph import build_graph

OUT_FILE = Path("day3_graph.md")  # CHANGE: where to write the diagram

graph = build_graph(checkpointer=InMemorySaver())
mermaid = graph.get_graph().draw_mermaid()

OUT_FILE.write_text(
    "# Day 3 agent graph (generated from agent_core/graph.py)\n\n"
    "Dotted arrows are conditional edges; solid arrows always run.\n\n"
    "```mermaid\n" + mermaid + "```\n",
    encoding="utf-8",
)
print(mermaid)
print(f"Written to {OUT_FILE}. Open it in VS Code and press Ctrl+Shift+V.")
