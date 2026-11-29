# Day 4 – AI Order Assistant with Tools

## Objective
Create an AI order assistant for Sweet Crumbs Home Bakery. It uses LangChain tools to check menu prices, check opening hours, and save confirmed orders to Google Sheets.

## Concepts covered
- LangChain `create_agent`
- Tool calling with `@tool`
- Pydantic order validation
- Groq chat model
- Google Sheets integration with `gspread`

## Requirements
- Python 3.9+
- Groq API key
- Google Cloud service-account JSON file
- Google Sheets API and Google Drive API enabled in the Google Cloud project

Install dependencies:

```bash
pip install langchain langchain-groq gspread google-auth pydantic
```

## Google Sheets setup
1. Create a service account in Google Cloud and download its JSON key.
2. Enable the Google Sheets API and Google Drive API.
3. Copy the service-account email address.
4. Share the `Sweet Crumbs Orders` spreadsheet with that email address (Editor access). If the script creates the spreadsheet, the service account owns it.
5. Keep the JSON key private; do not upload it to GitHub.

Set environment variables:

**Windows PowerShell**
```powershell
$env:GROQ_API_KEY="your_groq_api_key"
$env:GOOGLE_SERVICE_ACCOUNT_FILE="C:\path\to\service-account.json"
```

**macOS / Linux**
```bash
export GROQ_API_KEY="your_groq_api_key"
export GOOGLE_SERVICE_ACCOUNT_FILE="/path/to/service-account.json"
```

## Run

```bash
python task.py
```

The assistant can answer price and opening-hour questions. It should collect the customer's name, item, quantity, and pickup date before saving an order.

## Bakery menu used
| Item | Price |
|---|---:|
| Plum cake | Rs 500 |
| Chocolate cake | Rs 650 |
| Cupcake | Rs 80 |

## Files
- `task.py` – order assistant, tools, validation, and Google Sheets connection.
- `README.md` – setup and execution guide.
