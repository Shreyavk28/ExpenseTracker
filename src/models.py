from pydantic import BaseModel, Field, ConfigDict
from datetime import date as ExpenseDate


class Expense(BaseModel):
    id: int = Field(
        ...,
        gt=0,
        description="Unique expense ID"
    )

    title: str = Field(
        ...,
        min_length=1,
        max_length=100,
        description="Expense title"
    )

    amount: float = Field(
        ...,
        gt=0,
        description="Expense amount"
    )

    category: str = Field(
        ...,
        min_length=1,
        max_length=50,
        description="Expense category"
    )

    date: ExpenseDate = Field(
    ...,
    description="Expense date (YYYY-MM-DD)"
)

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "id": 1,
                "title": "Lunch",
                "amount": 250.0,
                "category": "Food",
                "date": "2026-08-01"
            }
        }
    )