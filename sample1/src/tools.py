"""
Math tools for the agentic system.

Provides add and multiply as LangChain tools that the LLM agent
can invoke during its reasoning loop.
"""

from langchain_core.tools import tool


@tool
def add(a: float, b: float) -> float:
    """Add two numbers together and return the result."""
    return a + b


@tool
def multiply(a: float, b: float) -> float:
    """Multiply two numbers together and return the result."""
    return a * b


math_tools = [add, multiply]
