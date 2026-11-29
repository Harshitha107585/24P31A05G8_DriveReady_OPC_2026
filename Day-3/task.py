"""Day 3: Sweet Crumbs Home Bakery chatbot with conversation history.

Set GROQ_API_KEY before running:
    Windows PowerShell: $env:GROQ_API_KEY="your_key"
    macOS/Linux:        export GROQ_API_KEY="your_key"
"""

import csv
import os
from pathlib import Path

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain.agents import create_agent

MODEL = "openai/gpt-oss-120b"

SYSTEM = """ROLE: You are the friendly assistant for Sweet Crumbs Home Bakery.
FACTS: Plum cake Rs 500. Chocolate cake Rs 650. Cupcake Rs 80 each.
       Orders need 24 hours' notice. All cakes have eggless versions.
RULES: Never promise a delivery time or place. If it isn't in FACTS,
       say "I'll check with the owner." Work out totals carefully.
FORMAT: Under 50 words, friendly, English or Telugu matching the customer."""


def build_chain():
    """Create a LangChain prompt -> model -> string-output chain."""
    if not os.getenv("GROQ_API_KEY"):
        raise RuntimeError("Set the GROQ_API_KEY environment variable first.")

    llm = ChatGroq(model=MODEL, temperature=0.3)
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", SYSTEM),
            MessagesPlaceholder("history"),
            ("human", "{question}"),
        ]
    )
    return prompt | llm | StrOutputParser(), llm


def ask(chain, history, question):
    """Ask a question while preserving earlier conversation messages."""
    answer = chain.invoke({"history": history, "question": question})
    history.extend([("human", question), ("ai", answer)])
    return answer


def run_tests(chain, csv_path="test.csv"):
    """Run optional CSV tests with 'question' and 'must_include' columns."""
    path = Path(csv_path)
    if not path.exists():
        print(f"Test file '{path}' not found; skipping CSV tests.")
        return

    with path.open("r", newline="", encoding="utf-8") as csv_file:
        rows = list(csv.DictReader(csv_file))

    if not rows:
        print("The test CSV has no rows.")
        return

    passed = 0
    for row in rows:
        answer = chain.invoke({"history": [], "question": row["question"]})
        ok = row["must_include"].lower() in answer.lower()
        passed += int(ok)
        print(("PASS" if ok else "FAIL"), "|", row["question"], "->", answer[:70])

    print(f"\n{passed}/{len(rows)} tests passed ({passed / len(rows):.0%}).")


def main():
    chain, llm = build_chain()
    history = []

    print("Sweet Crumbs chatbot is ready. Type 'exit' to stop.")
    print("Example:", ask(chain, history, "Hi, I'm Ravi. Do you make eggless cakes?"))
    print("Example:", ask(chain, history, "What's my name?"))

    run_tests(chain)

    # The original notebook also demonstrates an agent with no tools yet.
    agent_order = create_agent(model=llm, tools=[], system_prompt=SYSTEM)
    result_order = agent_order.invoke(
        {"messages": [{"role": "user", "content": "Do you make eggless cakes?"}]}
    )
    print("\nAgent demonstration:")
    print(result_order["messages"][-1].content)

    while True:
        question = input("\nYou: ").strip()
        if question.lower() in {"exit", "quit", "bye"}:
            print("Bot: Thank you for visiting Sweet Crumbs!")
            break
        if question:
            print("Bot:", ask(chain, history, question))


if __name__ == "__main__":
    main()
