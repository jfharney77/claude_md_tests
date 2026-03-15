#!/usr/bin/env bash
# install.sh — set up the sample1 math agent
# Usage: bash scripts/install.sh

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"

# ── Detect WSL ────────────────────────────────────────────────────────────────
IS_WSL=false
if grep -qiE "microsoft|wsl" /proc/version 2>/dev/null; then
    IS_WSL=true
fi

echo "================================================"
echo " sample1 — Math Agent Installer"
if $IS_WSL; then
    echo " (WSL mode: Ollama expected on Windows host)"
fi
echo "================================================"

# ── 1. Install uv if missing ──────────────────────────────────────────────────
if ! command -v uv &>/dev/null; then
    echo "[1/3] Installing uv..."
    curl -LsSf https://astral.sh/uv/install.sh | sh
    export PATH="$HOME/.local/bin:$PATH"
    echo "      uv installed at: $(command -v uv)"
else
    echo "[1/3] uv already installed: $(uv --version)"
fi

# ── 2. Ollama ─────────────────────────────────────────────────────────────────
if $IS_WSL; then
    echo "[2/3] WSL detected — skipping Ollama install (runs on Windows)."
    echo "      Ensure Ollama is running on Windows before continuing."
    echo ""
    echo "      To pull the model, open PowerShell/CMD on Windows and run:"
    echo "        ollama pull qwen2.5:latest"
    echo ""
    echo "      Also confirm your .env contains:"
    echo "        OLLAMA_BASE_URL=http://host.docker.internal:11434"
    echo "      (or replace host.docker.internal with the IP from:"
    echo "        cat /etc/resolv.conf | grep nameserver | awk '{print \$2}')"
    echo ""
else
    if ! command -v ollama &>/dev/null; then
        echo "[2/3] Installing Ollama..."
        curl -fsSL https://ollama.com/install.sh | sh
    else
        echo "[2/3] Ollama already installed: $(ollama --version 2>/dev/null || echo 'version unknown')"
    fi

    MODEL="qwen2.5:latest"
    if ! pgrep -x ollama &>/dev/null; then
        echo "      Starting ollama serve..."
        ollama serve &>/tmp/ollama.log &
        sleep 3
    fi
    echo "      Pulling model: $MODEL ..."
    ollama pull "$MODEL"
    echo "      Model ready."
fi

# ── 3. Install Python dependencies via uv ────────────────────────────────────
echo "[3/3] Installing Python dependencies..."
cd "$PROJECT_DIR"
uv sync
echo "      Dependencies installed into .venv"

echo ""
echo "================================================"
echo " Installation complete!"
echo " Run the agent with:  bash scripts/run.sh"
echo "================================================"
