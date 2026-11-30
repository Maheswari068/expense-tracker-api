# Expense Tracker API

A personal expense tracking application built using **Python, FastAPI, SQLite, SQLAlchemy, and GraphQL**.

## Features

- Create, view, update, and delete expenses.
- Manage expense categories.
- Filter expenses by category and date range.
- View monthly expense summaries.
- Get category-wise expense breakdowns.
- REST API using FastAPI.
- GraphQL API using Strawberry.
- Simple frontend using HTML, CSS, and JavaScript.
- Automated testing using Pytest.

## Tech Stack

- Python
- FastAPI
- SQLite
- SQLAlchemy
- Strawberry GraphQL
- HTML, CSS, JavaScript
- Pytest
- Postman

## Project Structure

```text
expense-tracker/
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── routes/
│   └── graphql/
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
├── tests/
├── seed.py
├── curl.md
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/Maheswari068/expense-tracker-api.git
cd expense-tracker-api
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
uvicorn app.main:app --reload
```

Open the frontend:

http://127.0.0.1:8000/

API documentation:

http://127.0.0.1:8000/docs

GraphQL endpoint:

http://127.0.0.1:8000/graphql

## Run Tests

```bash
pytest -v
```

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/categories/` | Get categories |
| POST | `/categories/` | Create category |
| PUT | `/categories/{id}` | Update category |
| DELETE | `/categories/{id}` | Delete category |
| GET | `/expenses/` | Get expenses |
| POST | `/expenses/` | Create expense |
| PUT | `/expenses/{id}` | Update expense |
| DELETE | `/expenses/{id}` | Delete expense |
| GET | `/summary?month=YYYY-MM` | Monthly summary |

## GraphQL

GraphQL endpoint:

`/graphql`

Supports expense and category queries, nested category details, and expense mutations.

## Postman

The Postman collection is included in the project:

`Expense Tracker API.postman_collection.json`

Import it into Postman to test the API requests.