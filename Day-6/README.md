# Day 6 – LangGraph Chatbot with Tools

## Objective
Build a chatbot workflow using LangGraph. The chatbot is powered by Groq and can call a Wikipedia search tool when it needs external information.

## Concepts covered
- LangGraph `StateGraph`
- Shared graph state with `TypedDict`
- Message history using `add_messages`
- Tool binding with `bind_tools`
- `ToolNode` and `tools_condition`
- Graph edges and compilation
- Streaming graph events

## Requirements
- Python 3.9+
- Groq API key
- Internet connection for Wikipedia searches

Install dependencies:

```bash
pip install langgraph langchain-groq langchain-community wikipedia typing-extensions
```

Set your API key:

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

Ask questions that may need Wikipedia information, such as `Who is Virat Kohli?` or `What is RLHF?`. Type `exit` to stop.

## Workflow
1. The user message enters the chatbot node.
2. The Groq model decides whether to answer directly or call the Wikipedia tool.
3. `tools_condition` routes tool calls to the tools node.
4. The tool result is passed back to the chatbot node.
5. The graph returns the assistant response.

## Note
The original notebook also initializes an arXiv tool, but the graph's `tools` list contains only the Wikipedia tool. This Python version keeps the connected tool behavior the same.

## Files
- `task.py` – LangGraph workflow and interactive chatbot.
- `README.md` – setup and workflow explanation.
