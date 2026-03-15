"""
LLM configuration module.

Loads model settings from config/config.yaml and returns a configured
LLM instance. Set llm.provider to "ollama" or "openai" to switch backends.

Ollama base URL resolution order (first wins):
  1. OLLAMA_BASE_URL env var  (set in .env — use this for WSL + Windows Ollama)
  2. llm.ollama.base_url in config.yaml
  3. http://localhost:11434 (hard-coded fallback)

OpenAI requires OPENAI_API_KEY in the .env file.
"""

import os
from pathlib import Path

import yaml
from dotenv import load_dotenv

# Load .env from project root
load_dotenv(Path(__file__).parent.parent / ".env")


def _load_config() -> dict:
    config_path = Path(__file__).parent.parent / "config" / "config.yaml"
    with open(config_path) as f:
        return yaml.safe_load(f)


def get_llm():
    """Return a configured LLM instance based on config/config.yaml provider setting."""
    config = _load_config()
    llm_cfg = config["llm"]
    provider = llm_cfg.get("provider", "ollama").lower()

    if provider == "openai":
        from langchain_openai import ChatOpenAI
        openai_cfg = llm_cfg["openai"]
        return ChatOpenAI(
            model=openai_cfg.get("model", "gpt-4o-mini"),
            temperature=openai_cfg.get("temperature", 0),
        )

    if provider == "ollama":
        from langchain_ollama import ChatOllama
        ollama_cfg = llm_cfg["ollama"]
        base_url = (
            os.environ.get("OLLAMA_BASE_URL")
            or ollama_cfg.get("base_url", "http://localhost:11434")
        )
        return ChatOllama(
            model=ollama_cfg.get("model", "qwen2.5:latest"),
            temperature=ollama_cfg.get("temperature", 0),
            base_url=base_url,
        )

    raise ValueError(f"Unknown LLM provider '{provider}'. Choose 'ollama' or 'openai'.")
