import os
from langchain_groq import ChatGroq

# Set your Groq API key before running this program.
# PowerShell:
#   $env:GROQ_API_KEY="your_groq_api_key"
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError(
        "GROQ_API_KEY is not set. Set it as an environment variable and run again."
    )

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
)

print("AI model initialized successfully")

SYSTEM = """You are the assistant for Sweet Crumbs Home Bakery.

Facts: we bake to order; orders need 24 hours' notice;
all cakes have eggless versions.

Rules: never promise delivery times;
if you do not know, say so.

Format: reply politely in under 60 words."""


def ask(question):
    return llm.invoke([
        ("system", SYSTEM),
        ("human", question)
    ]).content


if __name__ == "__main__":
    print("Sweet Crumbs Home Bakery chatbot")
    print("Type 'exit' to end the conversation.\n")

    while True:
        question = input("You: ").strip()

        if question.lower() == "exit":
            print("Chatbot: Thank you! Visit again.")
            break

        if not question:
            continue

        try:
            print("Chatbot:", ask(question))
        except Exception as error:
            print("Sorry, something went wrong:", error)
