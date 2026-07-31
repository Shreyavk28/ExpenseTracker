from fastapi import APIRouter, HTTPException, status
from src.models import Expense
from src.storage import load_expenses, save_expenses

router = APIRouter(tags=["Expenses"])


@router.post(
    "/expenses",
    status_code=status.HTTP_201_CREATED,
    summary="Create expense",
    description="Creates a new expense and stores it in the JSON file.",
    responses={
        201: {
            "description": "Expense created successfully."
        },
        400: {
            "description": "Expense ID already exists."
        }
    }
)
def add_expense(expense: Expense):
    expenses = load_expenses()

    for existing_expense in expenses:
        if existing_expense["id"] == expense.id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Expense ID already exists."
            )

    expenses.append(expense.model_dump(mode="json"))

    save_expenses(expenses)

    return {
        "message": "Expense added successfully.",
        "expense": expense
    }


@router.get(
    "/expenses",
    summary="Get all expenses",
    description="Returns all stored expenses."
)
def get_expenses():
    return load_expenses()


@router.get(
    "/expenses/category/{category}",
    summary="Get expenses by category",
    description="Returns all expenses that belong to the specified category."
)
def get_expenses_by_category(category: str):
    expenses = load_expenses()

    filtered_expenses = [
        expense
        for expense in expenses
        if expense["category"].lower() == category.lower()
    ]

    return filtered_expenses


@router.get(
    "/expenses/total",
    summary="Get total expenses",
    description="Returns the total amount of all expenses."
)
def get_total_expenses():
    expenses = load_expenses()

    total = sum(expense["amount"] for expense in expenses)

    return {
        "total_expenses": total
    }


@router.get(
    "/expenses/total/{category}",
    summary="Get category total",
    description="Returns the total amount spent for the specified category."
)
def get_category_total(category: str):
    expenses = load_expenses()

    total = sum(
        expense["amount"]
        for expense in expenses
        if expense["category"].lower() == category.lower()
    )

    return {
        "category": category,
        "total": total
    }


@router.delete(
    "/expenses/{expense_id}",
    status_code=status.HTTP_200_OK,
    summary="Delete expense",
    description="Deletes an expense using its unique ID.",
    responses={
        200: {
            "description": "Expense deleted successfully."
        },
        404: {
            "description": "Expense not found."
        }
    }
)
def delete_expense(expense_id: int):
    expenses = load_expenses()

    for expense in expenses:
        if expense["id"] == expense_id:
            expenses.remove(expense)
            save_expenses(expenses)

            return {
                "message": "Expense deleted successfully."
            }

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Expense not found."
    )