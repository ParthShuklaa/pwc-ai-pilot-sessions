"""Mock by default, live only with the right settings, and clear errors otherwise."""
import os

import pytest

from agent_core import config
from agent_core.config import ConfigError, get_settings, load_env
from agent_core.llm import MockToolCallingModel, get_model


@pytest.fixture
def no_env_file(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "ENV_FILE", tmp_path / "missing.env")
    for k in ("AZURE_OPENAI_ENDPOINT", "AZURE_OPENAI_API_KEY"):
        monkeypatch.delenv(k, raising=False)


def test_mock_is_the_default(no_env_file, monkeypatch):
    monkeypatch.delenv("MODE", raising=False)
    assert get_settings().mode == "mock"
    assert isinstance(get_model([]), MockToolCallingModel)


def test_unknown_mode_is_refused(no_env_file, monkeypatch):
    monkeypatch.setenv("MODE", "prod")
    with pytest.raises(ConfigError, match="MODE=mock"):
        get_settings()


def test_live_without_keys_names_what_is_missing(no_env_file, monkeypatch):
    monkeypatch.setenv("MODE", "live")
    with pytest.raises(ConfigError) as e:
        get_settings()
    assert "AZURE_OPENAI_ENDPOINT" in str(e.value) and "AZURE_OPENAI_API_KEY" in str(e.value)


def test_live_with_keys_reads_the_deployment(no_env_file, monkeypatch):
    monkeypatch.setenv("MODE", "live")
    monkeypatch.setenv("AZURE_OPENAI_ENDPOINT", "https://example.openai.azure.com/")
    monkeypatch.setenv("AZURE_OPENAI_API_KEY", "test-not-a-real-key")
    monkeypatch.setenv("AZURE_OPENAI_DEPLOYMENT", "gpt-4o")
    s = get_settings()
    assert (s.mode, s.azure_deployment) == ("live", "gpt-4o")


def test_env_file_is_read_but_never_overrides(tmp_path, monkeypatch):
    env = tmp_path / ".env"
    env.write_text("# comment\nMODE=live   # inline comment\nDEMO_ONLY_KEY='quoted value'\nexport OTHER=1\n")
    monkeypatch.setenv("MODE", "mock")  # already set: the file must not win
    monkeypatch.delenv("DEMO_ONLY_KEY", raising=False)
    monkeypatch.delenv("OTHER", raising=False)
    loaded = load_env(env)
    assert os.environ["MODE"] == "mock"
    assert os.environ["DEMO_ONLY_KEY"] == "quoted value" and loaded["OTHER"] == "1"
    monkeypatch.delenv("DEMO_ONLY_KEY")
    monkeypatch.delenv("OTHER")
