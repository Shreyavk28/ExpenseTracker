# AI_NOTES.md

## AI Tool Used

- ChatGPT (OpenAI)

---

## 1. Which parts of the code were AI-generated vs. written by you?

I used ChatGPT as a development assistant while building this project.

AI-assisted work included:
- Generating the initial FastAPI project structure.
- Suggesting implementations for the REST API endpoints.
- Generating helper functions for reading and writing expense data to a JSON file.
- Creating sample Pytest test cases.
- Drafting the initial versions of the README and AI_NOTES files.

My contributions included:
- Organizing the project into separate modules (`main.py`, `routes.py`, `models.py`, `storage.py`, and `tests`).
- Integrating and modifying the generated code.
- Configuring and running the application in VS Code.
- Testing all endpoints using Swagger UI.
- Debugging errors encountered during development.
- Running and verifying all Pytest test cases before submission.

---

## 2. What did you validate, test, or change in the AI's output, and why?

Before including the generated code in the project, I reviewed and tested it.

The following changes were made:

- Added validation to prevent duplicate expense IDs.
- Added input validation for positive amounts and non-empty fields using Pydantic.
- Added appropriate HTTP status codes (201, 400, and 404).
- Improved the Swagger documentation by adding endpoint summaries and descriptions.
- Organized the code into separate modules for better readability and maintainability.
- Verified all API endpoints using Swagger UI.
- Ran Pytest and fixed issues until all tests passed successfully.
- Verified that expense data persisted correctly in `expenses.json`.

These changes improved the overall quality, readability, and reliability of the application.

---

## 3. Any AI suggestion you decided not to use, and why?

I chose not to implement the following suggestions:

- Docker support, because it was optional for this assignment.
- Database integration (SQLite/MySQL/PostgreSQL), because the assignment allowed local JSON file storage.
- Additional optional features such as search and monthly summary endpoints, so I could focus on completing all mandatory requirements with a clean and well-tested implementation.