# Day 3 ΓÇô Chatbot with Conversation History

## Objective
Build a Sweet Crumbs Home Bakery chatbot using LangChain and Groq. The chatbot uses a prompt template, keeps conversation history, and demonstrates a LangChain agent without tools.

## Concepts covered
- `ChatGroq` language model
- `ChatPromptTemplate` and `MessagesPlaceholder`
- `StrOutputParser`
- Conversation history
- Optional CSV-based response tests
- Creating an agent with `create_agent`

## Requirements
- Python 3.9+
- A Groq API key

Install dependencies:

```bash
pip install langchain langchain-groq
```

Set your API key as an environment variable (do not put the key in this repository).

**Windows PowerShell**
```powershell
$env:GROQ_API_KEY="your_groq_api_key"
```

**macOS / Linux**
```bash
export GROQ_API_KEY="your_groq_api_key"
```

## Run

```bash
python task.py
```

The program demonstrates two questions to show that the chatbot remembers earlier messages, then starts an interactive chat. Type `exit` to stop.

## Optional CSV tests
Place a `test.csv` file beside `task.py` with these columns:

```csv
question,must_include
Do you make eggless cakes?,eggless
```

The test runner skips this step when `test.csv` is not present.

## Files
- `task.py` ΓÇô chatbot, history, optional tests, and agent demonstration.
- `README.md` ΓÇô setup and usage instructions.
