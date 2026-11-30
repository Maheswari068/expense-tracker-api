from urllib import response


def test_graphql_expenses(client):
    response = client.post(
        "/graphql",
        json={
            "query": """
                query {
                    expenses {
                        id
                        amount
                        description
                    }
                }
            """
        }
    )

    assert response.status_code == 200
    assert "data" in response.json()
    assert response.json()["data"]["expenses"] == []

def test_graphql_add_expense(client):
    category = client.post(
        "/categories/",
        json={"name": "Food"}
    ).json()

    response = client.post(
        "/graphql",
        json={
            "query": """
                mutation {
                    addExpense(input: {
                        amount: 250,
                        description: "Lunch",
                        spentOn: "2026-11-28",
                        categoryId: CATEGORY_ID
                    }) {
                        id
                        amount
                        description
                    }
                }
            """.replace("CATEGORY_ID", str(category["id"]))
        }
    )

    assert response.status_code == 200
    assert response.json()["data"]["addExpense"]["description"] == "Lunch"

def test_graphql_delete_expense(client):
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

    response = client.post(
        "/graphql",
        json={
            "query": f"""
                mutation {{
                    deleteExpense(id: {expense["id"]})
                }}
            """
        }
    )

    assert response.status_code == 200
    assert response.json()["data"]["deleteExpense"] is True

def test_graphql_delete_nonexistent_expense(client):
    response = client.post(
        "/graphql",
        json={
            "query": """
                mutation {
                    deleteExpense(id: 999)
                }
            """
        }
    )

    assert response.status_code == 200
    assert response.json()["data"] is None
    assert response.json()["errors"][0]["message"] == "Expense not found"
def test_graphql_categories(client):
    client.post(
        "/categories/",
        json={"name": "Food"}
    )

    response = client.post(
        "/graphql",
        json={
            "query": """
                query {
                    categories {
                        id
                        name
                    }
                }
            """
        }
    )

    assert response.status_code == 200
    assert len(response.json()["data"]["categories"]) == 1
    assert response.json()["data"]["categories"][0]["name"] == "Food"

def test_graphql_category_with_expenses(client):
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

    response = client.post(
        "/graphql",
        json={
            "query": """
                query {
                    categories {
                        name
                        expenses {
                            description
                            amount
                        }
                    }
                }
            """
        }
    )

    assert response.status_code == 200

    category_data = response.json()["data"]["categories"][0]

    assert category_data["name"] == "Food"
    assert category_data["expenses"][0]["description"] == "Lunch"


def test_graphql_filter_expenses_by_category(client):
    category1 = client.post(
        "/categories/",
        json={"name": "Food"}
    ).json()

    category2 = client.post(
        "/categories/",
        json={"name": "Travel"}
    ).json()

    client.post(
        "/expenses/",
        json={
            "amount": 200,
            "description": "Breakfast",
            "spent_on": "2026-11-10",
            "category_id": category1["id"]
        }
    )

    client.post(
        "/expenses/",
        json={
            "amount": 500,
            "description": "Bus ticket",
            "spent_on": "2026-11-12",
            "category_id": category2["id"]
        }
    )

    query = """
    query {
        expenses(categoryId: 1) {
            description
            category {
                name
            }
        }
    }
    """

    response = client.post(
        "/graphql",
        json={"query": query}
    )

    assert response.status_code == 200
    assert response.json()["data"]["expenses"][0]["description"] == "Breakfast"


def test_graphql_filter_expenses_by_date(client):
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

    query = """
    query {
        expenses(fromDate: "2026-11-15") {
            description
            spentOn
        }
    }
    """

    response = client.post(
        "/graphql",
        json={"query": query}
    )

    assert response.status_code == 200

    expenses = response.json()["data"]["expenses"]

    assert len(expenses) == 1
    assert expenses[0]["description"] == "Lunch"


def test_graphql_filter_expenses_to_date(client):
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

    query = """
    query {
        expenses(toDate: "2026-11-15") {
            description
            spentOn
        }
    }
    """

    response = client.post(
        "/graphql",
        json={"query": query}
    )

    assert response.status_code == 200

    expenses = response.json()["data"]["expenses"]

    assert len(expenses) == 1
    assert expenses[0]["description"] == "Breakfast"
