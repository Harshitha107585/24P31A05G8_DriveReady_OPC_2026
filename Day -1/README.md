# Day 1 – AI Customer Support Assistant

## Objective
Build a simple AI customer-support assistant for **Sweet Crumbs Home Bakery** using LangChain and Groq.

## What this task covers
- Connecting to a Groq-hosted language model using `ChatGroq`.
- Writing a system prompt with business facts and response rules.
- Sending customer questions to the assistant.
- Demonstrating a prompt-guard model using the Groq Python client.

## Requirements
- Python 3.9+
- A Groq API key

Install the required packages:

```bash
pip install langchain-groq groq
```

## Configure the API key

Set `GROQ_API_KEY` as an environment variable. Do not paste your API key into the source code or commit it to GitHub.

**Windows PowerShell:**
```powershell
$env:GROQ_API_KEY="your_api_key_here"
```

**macOS / Linux:**
```bash
export GROQ_API_KEY="your_api_key_here"
```

## Run

```bash
python task.py
```

## Example question
`Can I get my order tomorrow?`

The assistant is instructed to explain that orders require 24 hours' notice, offer eggless cake information when relevant, avoid promising delivery times, and respond politely in under 60 words.

## Files
- `task.py` – Python implementation of the Day 1 task.
- `README.md` – Task overview and setup instructions.
