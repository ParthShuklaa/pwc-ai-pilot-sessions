import sys
from pathlib import Path

import pytest

PACK = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PACK))


@pytest.fixture(autouse=True)
def clean_run(tmp_path, monkeypatch):
    """Each test runs in its own folder, in mock mode, with an empty ticket system."""
    monkeypatch.chdir(tmp_path)  # audit_log.jsonl and checkpoint files land here
    monkeypatch.setenv("MODE", "mock")
    from agent_core import tools
    tools.TICKETS.clear()
    yield
