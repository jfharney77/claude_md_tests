# Task: sample1 - Math Agentic System

## Plan

- [x] Create directory structure: sample1/{src,config,scripts}
- [x] Write pyproject.toml (uv project config)
- [x] Write config/config.yaml (LLM config)
- [x] Write src/llm.py (ChatOllama setup)
- [x] Write src/tools.py (add + multiply tools)
- [x] Write src/agent.py (LangGraph ReAct agent)
- [x] Write src/main.py (entry point with demo queries)
- [x] Write scripts/install.sh (install uv + ollama + deps + pull model)
- [x] Write scripts/run.sh (run the agent)
- [x] Verify syntax clean + import graph correct

## Review

All files created and verified:
- Python syntax: all 4 source files parse cleanly
- Import graph: all cross-module imports confirmed correct
- Scripts: executable, WSL-compatible, handle ollama serve lifecycle
- Config: YAML-driven, easy to swap models by editing config/config.yaml
- uv: pyproject.toml with hatchling backend; run via `uv run python src/main.py`
