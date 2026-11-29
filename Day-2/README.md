# Day 2 – AI Bakery Chatbot

## Objective
Create a simple AI chatbot for Sweet Crumbs Home Bakery using LangChain and the Groq chat model.

## Features
- Connects to Groq using `ChatGroq`.
- Uses the `openai/gpt-oss-120b` model with temperature set to `0`.
- Answers bakery customer questions using a system prompt.
- Supports an interactive conversation until the user types `exit`.

## Bakery information in the system prompt
- Cakes are baked to order.
- Orders need 24 hours' notice.
- All cakes have eggless versions.
- The chatbot must not promise delivery times.
- If it does not know an answer, it should say so.
- Replies should be polite and under 60 words.

## Requirements
- Python 3.9 or later
- A Groq API key

Install the required package:

```bash
pip install langchain-groq
```

## Set the API key

The original notebook retrieves the key from Google Colab Secrets using `userdata.get("Grokapi")`.
For running this Python file locally, set the key as an environment variable instead.

**Windows PowerShell:**

```powershell
$env:GROQ_API_KEY="your_groq_api_key"
```

## Run

```powershell
python task.py
```

Type a question at the `You:` prompt. Type `exit` to end the chat.

## Example questions
- How can I order?
- Do you provide eggless cakes?
