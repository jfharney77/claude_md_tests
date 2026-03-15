"""
Entry point for the sample1 math agent.

Runs a series of demonstration queries through the LangGraph ReAct agent
and prints each question and final answer to stdout.
"""

from src.agent import create_agent


DEMO_QUERIES = [
    "What is 15 + 27?",
    "What is 6 multiplied by 7?",
    "If I have 3 groups of 4 items and then add 5 more, how many do I have total?",
    "What is (8 + 12) multiplied by 3?",
]


def main() -> None:
    print("=== Sample1: Math Agent (LangGraph + Ollama) ===\n")
    agent, agent_cfg = create_agent()
    recursion_limit = agent_cfg.get("recursion_limit", 25)

    for query in DEMO_QUERIES:
        print(f"Question: {query}")
        result = agent.invoke(
            {"messages": [("human", query)]},
            config={"recursion_limit": recursion_limit},
        )
        final = result["messages"][-1]
        print(f"Answer:   {final.content}\n")


if __name__ == "__main__":
    main()
