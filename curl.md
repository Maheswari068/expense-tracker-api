# Expense Tracker API – cURL Commands

Base URL: `http://127.0.0.1:8000`

Start the FastAPI server before running these commands:

```bash
uvicorn app.main:app --reload
```

## 1. Check API

### Home
```bash
curl http://127.0.0.1:8000/
```

### Swagger Documentation
Open in browser:

```text
http://127.0.0.1:8000/docs
```

## 2. Category API

### Create Category
```bash
curl -X POST http://127.0.0.1:8000/categories/ \
-H "Content-Type: application/json" \
-d '{"name": "Food"}'
```

### Get All Categories
```bash
curl http://127.0.0.1:8000/categories/
```

### Get Category by ID
```bash
curl http://127.0.0.1:8000/categories/1
```

### Update Category
```bash
curl -X PUT http://127.0.0.1:8000/categories/1 \
-H "Content-Type: application/json" \
-d '{"name": "Groceries"}'
```

### Delete Category
```bash
curl -X DELETE http://127.0.0.1:8000/categories/1
```

Note: A category cannot be deleted if expenses are associated with it.

## 3. Expense API

### Create Expense
```bash
curl -X POST http://127.0.0.1:8000/expenses/ \
-H "Content-Type: application/json" \
-d '{
    "amount": 300,
    "description": "Lunch",
    "spent_on": "2026-11-20",
    "category_id": 1
}'
```

### Get All Expenses
```bash
curl http://127.0.0.1:8000/expenses/
```

### Get Expense by Filters

Filter by category:
```bash
curl "http://127.0.0.1:8000/expenses/?category_id=1"
```

Filter by date range:
```bash
curl "http://127.0.0.1:8000/expenses/?from_date=2026-11-01&to_date=2026-11-30"
```

Combine filters:
```bash
curl "http://127.0.0.1:8000/expenses/?category_id=1&from_date=2026-11-01&to_date=2026-11-30"
```

### Update Expense
```bash
curl -X PUT http://127.0.0.1:8000/expenses/1 \
-H "Content-Type: application/json" \
-d '{
    "amount": 450,
    "description": "Dinner",
    "spent_on": "2026-11-21",
    "category_id": 1
}'
```

### Delete Expense
```bash
curl -X DELETE http://127.0.0.1:8000/expenses/1
```

## 4. Monthly Summary API

Get the summary for November 2026:

```bash
curl "http://127.0.0.1:8000/summary?month=2026-11"
```

This returns:
- Total monthly spending
- Category-wise spending
- Percentage spent in each category

## 5. GraphQL API

GraphQL endpoint:

```text
http://127.0.0.1:8000/graphql
```

### Get All Expenses

```bash
curl -X POST http://127.0.0.1:8000/graphql \
-H "Content-Type: application/json" \
-d '{"query": "{ expenses { id amount description spentOn categoryId category { id name } } }"}'
```

### Get Expenses by Category

```bash
curl -X POST http://127.0.0.1:8000/graphql \
-H "Content-Type: application/json" \
-d '{"query": "{ expenses(categoryId: 1) { id description amount category { name } } }"}'
```

### Get Expenses by Date Range

```bash
curl -X POST http://127.0.0.1:8000/graphql \
-H "Content-Type: application/json" \
-d '{"query": "{ expenses(fromDate: \"2026-11-01\", toDate: \"2026-11-30\") { id description amount spentOn } }"}'
```

### Get Categories with Their Expenses

```bash
curl -X POST http://127.0.0.1:8000/graphql \
-H "Content-Type: application/json" \
-d '{"query": "{ categories { id name expenses { id amount description spentOn } } }"}'
```

### Add Expense – Mutation

```bash
curl -X POST http://127.0.0.1:8000/graphql \
-H "Content-Type: application/json" \
-d '{"query": "mutation { addExpense(input: { amount: 250, description: \"Snacks\", spentOn: \"2026-11-22\", categoryId: 1 }) { id amount description } }"}'
```

### Delete Expense – Mutation

```bash
curl -X POST http://127.0.0.1:8000/graphql \
-H "Content-Type: application/json" \
-d '{"query": "mutation { deleteExpense(id: 1) }"}'
```


---

## 6. Testing

Run all automated tests:

```bash
pytest -v
```

Run a specific test file:

```bash
pytest tests/test_main.py -v
```

Run GraphQL tests:

```bash
pytest tests/test_graphql.py -v
```