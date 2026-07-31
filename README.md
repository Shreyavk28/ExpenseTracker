# Smart Expense Tracker API

## Description

Smart Expense Tracker API is a RESTful web service built using **FastAPI** to manage daily expenses. It allows users to create, view, filter, calculate, and delete expense records. The application stores data locally in a JSON file and provides interactive API documentation using Swagger UI.

---

## Features

- Create a new expense
- View all expenses
- Filter expenses by category
- Calculate total expenses
- Calculate category-wise total expenses
- Delete an expense
- Input validation using Pydantic
- Interactive API documentation with Swagger UI
- Unit testing using Pytest

---

## Project Structure

```text
ExpenseTracker/
│
├── src/
│   ├── main.py
│   ├── models.py
│   ├── routes.py
│   └── storage.py
│
├── tests/
│   └── test_api.py
│
├── expenses.json
├── requirements.txt
├── README.md
├── AI_NOTES.md
└── .gitignore
```

---

## Technologies Used

- Python
- FastAPI
- Pydantic
- JSON
- Pytest
- Uvicorn

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd ExpenseTracker
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment (Windows):

```bash
venv\Scripts\activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Application

Start the FastAPI server:

```bash
uvicorn src.main:app --reload
```

The application will be available at:

```
http://127.0.0.1:8000
```

---

## API Documentation

Swagger UI:

```
http://127.0.0.1:8000/docs
```

OpenAPI Schema:

```
http://127.0.0.1:8000/openapi.json
```

---

## Running Tests

Execute the test suite using:

```bash
pytest
```

---

## Sample Expense

```json
{
    "id": 1,
    "title": "Lunch",
    "amount": 250,
    "category": "Food",
    "date": "2026-08-01"
}
```

---

## Validation

The API validates:

- Expense ID must be greater than 0.
- Expense title cannot be empty.
- Expense amount must be greater than 0.
- Expense category cannot be empty.
- Duplicate expense IDs are not allowed.

---

## Author

Shreya V K