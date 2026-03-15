"""
LangGraph agentic workflow.

Builds a ReAct-style agent that can use the math tools (add, multiply)
to answer user queries. The graph loops between an LLM reasoning node
and a tool-execution node until the model produces a final answer.
"""

from pathlib import Path

import yaml
from langgraph.prebuilt import create_react_agent

from src.llm import get_llm
from src.tools import math_tools


def _load_config() -> dict:
    config_path = Path(__file__).parent.parent / "config" / "config.yaml"
    with open(config_path) as f:
        return yaml.safe_load(f)


def create_agent():
    """Create and return the compiled LangGraph math agent."""
    config = _load_config()
    llm = get_llm()
    agent = create_react_agent(
        llm,
        math_tools,
    )
    return agent, config.get("agent", {})
