"""Day 4: Sweet Crumbs Home Bakery order assistant with tools and Google Sheets.

Required environment variables:
    GROQ_API_KEY
    GOOGLE_SERVICE_ACCOUNT_FILE  (path to a Google service-account JSON file)

Share the target Google spreadsheet with the service-account email address.
"""

import os
from typing import Literal

import gspread
from google.oauth2.service_account import Credentials
from pydantic import BaseModel, Field
from langchain.tools import tool
from langchain_groq import ChatGroq
from langchain.agents import create_agent

MODEL = "openai/gpt-oss-20b"
MENU = {"plum cake": 500, "chocolate cake": 650, "cupcake": 80}
HOURS = {
    "monday": "9 am to 8 pm",
    "tuesday": "9 am to 8 pm",
    "wednesday": "9 am to 8 pm",
    "thursday": "9 am to 8 pm",
    "friday": "9 am to 8 pm",
    "saturday": "9 am to 8 pm",
    "sunday": "10 am to 6 pm",
}


class Order(BaseModel):
    """A cake order extracted from a customer's chat message."""
    name: str = Field(description="Customer's first name")
    item: Literal["plum cake", "chocolate cake", "cupcake"] = Field(
        description="Menu item"
    )
    qty: int = Field(description="How many", ge=1)
    date: str = Field(description="Pickup date as the customer said it")
    eggless: bool = Field(description="True if the customer asked for eggless")


def connect_google_sheet():
    """Connect with a service account and open/create the orders spreadsheet."""
    credentials_file = os.getenv("GOOGLE_SERVICE_ACCOUNT_FILE")
    if not credentials_file:
        raise RuntimeError(
            "Set GOOGLE_SERVICE_ACCOUNT_FILE to your service-account JSON path."
        )

    scopes = [
        "https://www.googleapis.com/auth/spreadsheets",
        "https://www.googleapis.com/auth/drive",
    ]
    credentials = Credentials.from_service_account_file(
        credentials_file, scopes=scopes
    )
    gc = gspread.authorize(credentials)

    try:
        spreadsheet = gc.open("Sweet Crumbs Orders")
    except gspread.SpreadsheetNotFound:
        spreadsheet = gc.create("Sweet Crumbs Orders")

    worksheet = spreadsheet.sheet1
    if not worksheet.get_all_values():
        worksheet.append_row(["name", "item", "qty", "date", "eggless", "total"])

    print("Google Sheet ready:", spreadsheet.url)
    return worksheet


def build_agent():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("Set the GROQ_API_KEY environment variable first.")

    worksheet = connect_google_sheet()
    llm = ChatGroq(model=MODEL, temperature=0.2, max_retries=3)

    @tool
    def get_price(item: str, qty: int = 1) -> str:
        """Get the total price in rupees for a quantity of one menu item.

        Args:
            item: Menu item, e.g. "plum cake", "chocolate cake" or "cupcake".
            qty: How many the customer wants.
        """
        price = MENU.get(item.lower().strip())
        if price is None:
            return f"'{item}' is not on the menu. We have: {', '.join(MENU)}."
        return f"{qty} x {item} = Rs {price * qty}"

    @tool
    def is_open(day: str) -> str:
        """Check the bakery's opening hours for a day of the week."""
        hours = HOURS.get(day.lower().strip())
        return (
            f"Open {hours} on {day}."
            if hours
            else f"'{day}' is not a day of the week."
        )

    @tool
    def log_order(name: str, item: str, qty: int, date: str, eggless: bool) -> str:
        """Save a confirmed cake order to the Orders sheet.

        Use only after the customer has given their name, item, quantity,
        and pickup date.
        """
        try:
            order = Order(
                name=name,
                item=item.lower().strip(),
                qty=qty,
                date=date,
                eggless=eggless,
            )
        except Exception as exc:
            return f"Could not save the order: {exc}. Ask the customer to correct it."

        total = MENU[order.item] * order.qty
        worksheet.append_row(
            [
                order.name,
                order.item,
                order.qty,
                order.date,
                "yes" if order.eggless else "no",
                total,
            ]
        )
        return (
            f"Saved: {order.qty} x {order.item} for {order.name} "
            f"on {order.date}, Rs {total}."
        )

    system_prompt = """ROLE: You are the friendly order assistant for Sweet Crumbs Home Bakery.
FACTS: Orders need 24 hours' notice. All cakes have eggless versions.
RULES: Always use get_price for prices and is_open for timings; never guess them.
       Before log_order, make sure you have name, item, quantity and pickup date;
       ask if any detail is missing. After saving, read the order back with the total.
FORMAT: Under 60 words, friendly, English or Telugu matching the customer."""

    return create_agent(
        model=llm,
        tools=[get_price, is_open, log_order],
        system_prompt=system_prompt,
    )


def main():
    agent = build_agent()
    history = []

    print("Sweet Crumbs order assistant is ready. Type 'exit' to stop.")
    while True:
        user_text = input("\nYou: ").strip()
        if user_text.lower() in {"exit", "quit", "bye"}:
            print("Bot: Thank you!")
            break
        if not user_text:
            continue

        result = agent.invoke(
            {"messages": history + [{"role": "user", "content": user_text}]}
        )
        history = result["messages"]
        print("Bot:", history[-1].content)


if __name__ == "__main__":
    main()
