# sample1 — Math Agent (LangGraph + Ollama / OpenAI)

A simple agentic system that answers math questions using **add** and **multiply** tools, powered by [LangGraph](https://github.com/langchain-ai/langgraph). Supports two LLM backends:

- **Ollama** (default) — runs locally with `qwen2.5:latest`
- **OpenAI** — uses `gpt-4o-mini` (or any OpenAI chat model)

Switch between them with a single line in `config/config.yaml`.

## Prerequisites

- WSL (Ubuntu or similar) or Linux
- `curl` installed
- Internet access on first install (to download uv and the model)

## WSL + Windows Ollama Setup

If Ollama is installed on **Windows** (not inside WSL), do the following once:

**1. On Windows** — pull the model in PowerShell or CMD:
```powershell
ollama pull qwen2.5:latest
```

**2. In WSL** — set the base URL in your `.env` so the agent can reach Windows Ollama:
```bash
cp .env.example .env
```

`host.docker.internal` resolves to the Windows host on WSL2 (Windows 11+) and is already set as the default. If it doesn't work on your machine, replace it with the actual Windows host IP:
```bash
cat /etc/resolv.conf | grep nameserver | awk '{print $2}'
# e.g. 172.28.240.1  →  set OLLAMA_BASE_URL=http://172.28.240.1:11434
```

The install and run scripts automatically detect WSL and skip trying to start Ollama locally.

## Quick Start

### 1. Install dependencies

```bash
cd sample1
bash scripts/install.sh
```

This will:
- Install [uv](https://github.com/astral-sh/uv) if not present
- Install [Ollama](https://ollama.com) if not present
- Create a Python virtual environment and install all packages
- Pull the `qwen2.5:latest` model locally

### 2. (OpenAI only) Set your API key

```bash
cp .env.example .env
# then edit .env and replace sk-... with your real key
```

`.env` is git-ignored and never committed.

### 3. Run the agent

```bash
bash scripts/run.sh
```

Expected output:

```
=== Sample1: Math Agent (LangGraph + Ollama) ===

Question: What is 15 + 27?
Answer:   42

Question: What is 6 multiplied by 7?
Answer:   42

Question: If I have 3 groups of 4 items and then add 5 more, how many do I have total?
Answer:   17

Question: What is (8 + 12) multiplied by 3?
Answer:   60
```

## Running manually with uv

```bash
cd sample1

# Ollama only — ensure ollama is serving
ollama serve &

uv run python src/main.py
```

## Configuration

All settings live in `config/config.yaml`.

### Switching providers

```yaml
llm:
  provider: "ollama"   # change to "openai" to use OpenAI
```

### Ollama settings

```yaml
llm:
  ollama:
    model: "qwen2.5:latest"   # any Ollama model with tool-calling support
    temperature: 0
    base_url: "http://localhost:11434"
```

To use a different Ollama model, update `model` and run `ollama pull <model>` first.

### OpenAI settings

```yaml
llm:
  openai:
    model: "gpt-4o-mini"   # any OpenAI chat model
    temperature: 0
```

OpenAI requires `OPENAI_API_KEY` in your `.env` file (see step 2 above).

## Project Structure

```
sample1/
├── .env                # your secrets — git-ignored, never committed
├── .env.example        # template to copy from
├── .gitignore
├── config/
│   └── config.yaml     # provider flag + LLM settings
├── scripts/
│   ├── install.sh      # one-time setup
│   └── run.sh          # run the agent
├── src/
│   ├── llm.py          # LLM factory (Ollama or OpenAI, driven by config)
│   ├── tools.py        # add and multiply tools
│   ├── agent.py        # LangGraph ReAct agent
│   └── main.py         # entry point
└── pyproject.toml      # uv/Python project config
```
