def test_home(client):
    response = client.get("/")

    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    assert "Expense Tracker" in response.text
    
def test_create_category(client):
    response = client.post(
        "/categories/",
        json={"name": "Test Category"}
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Test Category"

def test_create_duplicate_category(client):
    client.post(
        "/categories/",
        json={"name": "Food"}
    )

    response = client.post(
        "/categories/",
        json={"name": "Food"}
    )

    assert response.status_code == 409

def test_get_categories(client):
    client.post(
        "/categories/",
        json={"name": "Food"}
    )

    response = client.get("/categories/")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "Food"

def test_delete_nonexistent_category(client):
    response = client.delete("/categories/999")

    assert response.status_code == 404

def test_create_expense(client):
    category = client.post(
        "/categories/",
        json={"name": "Food"}
    ).json()

    response = client.post(
        "/expenses/",
        json={
            "amount": 250,
            "description": "Lunch",
            "spent_on": "2026-11-28",
            "category_id": category["id"]
        }
    )

    assert response.status_code == 201
    assert response.json()["description"] == "Lunch"
    assert response.json()["amount"] == 250
    assert response.json()["category"]["name"] == "Food"

def test_get_expenses(client):
    category = client.post(
        "/categories/",
        json={"name": "Food"}
    ).json()

    client.post(
        "/expenses/",
        json={
            "amount": 250,
            "description": "Lunch",
            "spent_on": "2026-11-28",
            "category_id": category["id"]
        }
    )

    response = client.get("/expenses/")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["description"] == "Lunch"
    assert response.json()[0]["category"]["name"] == "Food"

def test_create_expense_invalid_amount(client):
    category = client.post(
        "/categories/",
        json={"name": "Food"}
    ).json()

    response = client.post(
        "/expenses/",
        json={
            "amount": 0,
            "description": "Lunch",
            "spent_on": "2026-11-28",
            "category_id": category["id"]
        }
    )

    assert response.status_code == 422

def test_delete_expense(client):
    category = client.post(
        "/categories/",
        json={"name": "Food"}
    ).json()

    expense = client.post(
        "/expenses/",
        json={
            "amount": 250,
            "description": "Lunch",
            "spent_on": "2026-11-28",
            "category_id": category["id"]
        }
    ).json()

    response = client.delete(
        f"/expenses/{expense['id']}"
    )

    assert response.status_code == 204

def test_delete_nonexistent_expense(client):
    response = client.delete("/expenses/999")

    assert response.status_code == 404

def test_filter_expenses_by_category(client):
    food = client.post(
        "/categories/",
        json={"name": "Food"}
    ).json()

    travel = client.post(
        "/categories/",
        json={"name": "Travel"}
    ).json()

    client.post(
        "/expenses/",
        json={
            "amount": 250,
            "description": "Lunch",
            "spent_on": "2026-11-28",
            "category_id": food["id"]
        }
    )

    client.post(
        "/expenses/",
        json={
            "amount": 500,
            "description": "Bus ticket",
            "spent_on": "2026-11-28",
            "category_id": travel["id"]
        }
    )

    response = client.get(
        f"/expenses/?category_id={food['id']}"
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["description"] == "Lunch"

def test_monthly_summary(client):
    category = client.post(
        "/categories/",
        json={"name": "Food"}
    ).json()

    client.post(
        "/expenses/",
        json={
            "amount": 200,
            "description": "Breakfast",
            "spent_on": "2026-11-10",
            "category_id": category["id"]
        }
    )

    client.post(
        "/expenses/",
        json={
            "amount": 300,
            "description": "Lunch",
            "spent_on": "2026-11-20",
            "category_id": category["id"]
        }
    )

    response = client.get("/summary?month=2026-11")

    assert response.status_code == 200
    assert response.json()["total"] == 500

def test_monthly_summary_invalid_month(client):
    response = client.get("/summary?month=invalid")

    assert response.status_code == 400