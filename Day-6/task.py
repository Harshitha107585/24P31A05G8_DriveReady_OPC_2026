"""Day 6: LangGraph chatbot with a Wikipedia search tool.

Set GROQ_API_KEY before running:
    Windows PowerShell: $env:GROQ_API_KEY="your_key"
    macOS/Linux:        export GROQ_API_KEY="your_key"
"""

import os
from typing import Annotated
from typing_extensions import TypedDict

from langchain_groq import ChatGroq
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_community.tools import WikipediaQueryRun
from langgraph.graph import StateGraph, START
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition

MODEL = "openai/gpt-oss-120b"


class State(TypedDict):
    """State passed between the chatbot and tool nodes."""
    messages: Annotated[list, add_messages]


def build_graph():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("Set the GROQ_API_KEY environment variable first.")

    # The notebook creates a Wikipedia tool and connects it to the graph.
    wikipedia_wrapper = WikipediaAPIWrapper(
        top_k_results=1,
        doc_content_chars_max=300,
    )
    wiki_tool = WikipediaQueryRun(api_wrapper=wikipedia_wrapper)
    tools = [wiki_tool]

    llm = ChatGroq(
        api_key=api_key,
        model=MODEL,
    )
    llm_with_tools = llm.bind_tools(tools=tools)

    def chatbot(state: State):
        return {"messages": [llm_with_tools.invoke(state["messages"])]}

    graph_builder = StateGraph(State)
    graph_builder.add_node("chatbot", chatbot)
    graph_builder.add_node("tools", ToolNode(tools=tools))
    graph_builder.add_conditional_edges("chatbot", tools_condition)
    graph_builder.add_edge("tools", "chatbot")
    graph_builder.add_edge(START, "chatbot")

    return graph_builder.compile()


def main():
    graph = build_graph()
    print("LangGraph Wikipedia chatbot is ready. Type 'exit' to stop.")

    while True:
        user_input = input("\nYou: ").strip()
        if user_input.lower() in {"exit", "quit", "bye"}:
            print("Bot: Goodbye!")
            break
        if not user_input:
            continue

        events = graph.stream(
            {"messages": [("user", user_input)]},
            stream_mode="values",
        )
        for event in events:
            event["messages"][-1].pretty_print()


if __name__ == "__main__":
    main()
