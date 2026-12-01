# Expense Tracker API

A personal expense tracking application built using **Python, FastAPI, SQLAlchemy, SQLite, PostgreSQL, and GraphQL**.

The application supports local development using SQLite and Docker-based deployment using PostgreSQL.

## Features

- Create, view, update, and delete expenses.
- Manage expense categories.
- Filter expenses by category and date range.
- View monthly expense summaries.
- Get category-wise expense breakdowns.
- REST API using FastAPI.
- GraphQL API using Strawberry.
- Simple frontend using HTML, CSS, and JavaScript.
- PostgreSQL database running in a Docker container.
- Docker Compose for managing application and database containers.
- Persistent PostgreSQL storage using Docker volumes.
- Automated testing using Pytest.

## Tech Stack

- Python
- FastAPI
- SQLAlchemy
- SQLite
- PostgreSQL
- Psycopg
- Strawberry GraphQL
- HTML, CSS, JavaScript
- Docker and Docker Compose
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
├── Dockerfile
├── compose.yaml
├── .dockerignore
├── migrate_sqlite_to_postgres.py
├── seed.py
├── requirements.txt
├── curl.md
├── README.md
└── Expense Tracker API.postman_collection.json
```

## Installation

Clone the repository:

```bash
git clone https://github.com/Maheswari068/expense-tracker-api.git
cd expense-tracker-api
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate it on macOS/Linux:

```bash
source .venv/bin/activate
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run Locally Using SQLite

The application uses SQLite by default when the `DATABASE_URL` environment variable is not provided.

Run:

```bash
uvicorn app.main:app --reload
```

Open the application:

- Frontend: http://127.0.0.1:8000/
- Swagger documentation: http://127.0.0.1:8000/docs
- GraphQL: http://127.0.0.1:8000/graphql

## Run Using Docker and PostgreSQL

### Prerequisites

- Docker Desktop installed and running.
- Git installed.

No separate Python or PostgreSQL installation is required on the host machine.

### Start the application

Build the API image and start both containers:

```bash
docker compose up --build -d
```

For subsequent starts, use:

```bash
docker compose up -d
```

### Check running containers

```bash
docker compose ps
```

### Access the application

- Frontend: http://localhost:8000/
- Swagger documentation: http://localhost:8000/docs
- GraphQL: http://localhost:8000/graphql

### View logs

API logs:

```bash
docker compose logs api
```

PostgreSQL logs:

```bash
docker compose logs db
```

### Stop the application

```bash
docker compose down
```

This removes the containers but preserves the PostgreSQL data in the named Docker volume.

**Important:** Avoid `docker compose down -v` unless you intentionally want to delete the database volume and its data.

## Docker Architecture

The application uses two separate containers:

1. **API container:** Runs the FastAPI application, Python dependencies, REST API, and GraphQL API.
2. **Database container:** Runs PostgreSQL and stores application data.

Docker Compose manages both containers and their communication.

A named Docker volume called `postgres_data` persists PostgreSQL data even when containers are removed and recreated.

## Database Configuration

The application supports two database configurations:

| Environment | Database |
|---|---|
| Local execution | SQLite |
| Docker Compose | PostgreSQL |

The database URL is configurable through the `DATABASE_URL` environment variable.

SQLAlchemy manages database connections and ORM operations.

## Database Migration: SQLite to PostgreSQL

An existing SQLite database can be migrated into PostgreSQL using the migration script.

### Migration steps

1. Keep a backup of the original SQLite database.

2. Start Docker:

```bash
docker compose up -d
```

3. Copy the SQLite database into the API container:

```bash
docker compose cp expense_tracker.db api:/app/expense_tracker.db
```

4. Execute the migration script:

```bash
docker compose exec api python migrate_sqlite_to_postgres.py
```

5. Verify the migrated records:

```bash
docker compose exec db psql -U expense_user -d expense_tracker -c "SELECT COUNT(*) FROM categories;"

docker compose exec db psql -U expense_user -d expense_tracker -c "SELECT COUNT(*) FROM expenses;"
```

The migration script preserves record IDs and category relationships.

**Notes