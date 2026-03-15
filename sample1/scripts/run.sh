#!/usr/bin/env bash
# run.sh — run the sample1 math agent
# Usage: bash scripts/run.sh

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"

export PATH="$HOME/.local/bin:$PATH"

# ── Detect WSL ────────────────────────────────────────────────────────────────
IS_WSL=false
if grep -qiE "microsoft|wsl" /proc/version 2>/dev/null; then
    IS_WSL=true
fi

# ── Ollama lifecycle ──────────────────────────────────────────────────────────
if $IS_WSL; then
    # Ollama runs on Windows — nothing to start in WSL.
    # OLLAMA_BASE_URL in .env points to the Windows host.
    :
else
    if ! pgrep -x ollama &>/dev/null; then
        echo "Starting ollama serve..."
        ollama serve &>/tmp/ollama.log &
        sleep 3
    fi
fi

cd "$PROJECT_DIR"
echo "Running sample1 math agent..."
echo ""

uv run python src/main.py "$@"
