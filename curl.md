
# Expense Tracker API - cURL Commands

## 1. Home

curl http://127.0.0.1:8000/

## 2. Get All Categories

curl http://127.0.0.1:8000/categories/

## 3. Create Category

curl -X POST http://127.0.0.1:8000/categories/ \
-H "Content-Type: application/json" \
-d '{"name": "Healthcare"}'

## 4. Get All Expenses

curl http://127.0.0.1:8000/expenses/

## 5. Create Expense

curl -X POST http://127.0.0.1:8000/expenses/ \
-H "Content-Type: application/json" \
-d '{"amount": 300, "description": "Lunch", "spent_on": "2026-11-20", "category_id": 1}'

## 6. Filter Expenses by Category

curl "http://127.0.0.1:8000/expenses/?category_id=1"

## 7. Filter Expenses by Date

curl "http://127.0.0.1:8000/expenses/?from_date=2026-11-01&to_date=2026-11-30"

## 8. Monthly Summary

curl "http://127.0.0.1:8000/summary?month=2026-11"

## 9. GraphQL - Get Expenses

curl -X POST http://127.0.0.1:8000/graphql \
-H "Content-Type: application/json" \
-d '{"query": "{ expenses { id description amount } }"}'
