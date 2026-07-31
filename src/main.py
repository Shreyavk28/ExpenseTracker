from fastapi import FastAPI
from src.routes import router

app = FastAPI(
    title="Smart Expense Tracker API",
    description="""
A REST API for managing daily expenses.

## Features

- Add a new expense
- View all expenses
- Filter expenses by category
- Calculate total expenses
- Calculate category-wise total
- Delete an expense
""",
    version="1.0.0"
)

app.include_router(router)


@app.get(
    "/",
    tags=["Home"],
    summary="Home",
    description="Returns a welcome message."
)
def home():
    return {
        "message": "Welcome to Smart Expense Tracker API"
    }