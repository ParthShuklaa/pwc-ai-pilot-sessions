"""Settings for the demo pack, read from the environment and from .env.

.env sits in the pack's top folder (copy .env.example). Values already set in the
environment win over .env, so CI and Key Vault can override a file on disk.
No extra package is needed: python-dotenv is not required.
"""
from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

PACK_ROOT = Path(__file__).resolve().parent.parent
ENV_FILE = PACK_ROOT / ".env"
MODES = {"mock", "live"}
LIVE_REQUIRED = ("AZURE_OPENAI_ENDPOINT", "AZURE_OPENAI_API_KEY")


class ConfigError(RuntimeError):
    """Raised with a message that says exactly what to fix."""


def load_env(path: Path = ENV_FILE) -> dict[str, str]:
    """Read KEY=VALUE lines from .env into os.environ (never overwriting). Returns what it set."""
    loaded: dict[str, str] = {}
    if not path.exists():
        return loaded
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip().removeprefix("export ").strip()
        value = value.split(" #", 1)[0].strip().strip('"').strip("'")  # drop inline comments and quotes
        if key and key not in os.environ:
            os.environ[key] = value
            loaded[key] = value
    return loaded


@dataclass(frozen=True)
class Settings:
    mode: str
    azure_endpoint: str = ""
    azure_deployment: str = "gpt-4o-mini"
    azure_api_version: str = "2024-10-21"


def get_settings() -> Settings:
    """Validate the settings once, with errors a learner can act on."""
    load_env()
    mode = os.getenv("MODE", "mock").strip().lower()  # CHANGE: MODE=live in .env when Azure OpenAI is ready
    if mode not in MODES:
        raise ConfigError(f"MODE={mode!r} is not valid. Use MODE=mock (no keys) or MODE=live (Azure OpenAI).")
    if mode == "mock":
        return Settings(mode="mock")
    missing = [k for k in LIVE_REQUIRED if not os.getenv(k)]
    if missing:
        raise ConfigError(
            "MODE=live needs " + ", ".join(missing) + ". Add them to .env (see .env.example) "
            "or set MODE=mock to run without keys.")
    return Settings(
        mode="live",
        azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
        azure_deployment=os.getenv("AZURE_OPENAI_DEPLOYMENT", "gpt-4o-mini"),
        azure_api_version=os.getenv("AZURE_OPENAI_API_VERSION", "2024-10-21"),
    )
