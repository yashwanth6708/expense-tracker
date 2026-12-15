def test_add_income_transaction(client):

    # Register a user
    client.post(
        "/auth/register",
        json={
            "name": "Transaction User",
            "email": "transaction@example.com",
            "password": "password123"
        }
    )

    # Login
    login_response = client.post(
        "/auth/login",
        json={
            "email": "transaction@example.com",
            "password": "password123"
        }
    )

    token = login_response.json()["access_token"]

    # Add income transaction
    response = client.post(
        "/transactions/",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "amount": 5000,
            "transaction_type": "Income",
            "category_id": 1,
            "describe": "Monthly Salary",
            "transaction_date": "2026-12-15"
        }
    )

    assert response.status_code == 200
    assert response.json()["message"] == "Transaction added successfully"

def test_add_expense_transaction(client):

    client.post(
        "/auth/register",
        json={
            "name": "Expense User",
            "email": "expense@example.com",
            "password": "password123"
        }
    )

    login_response = client.post(
        "/auth/login",
        json={
            "email": "expense@example.com",
            "password": "password123"
        }
    )

    token = login_response.json()["access_token"]

    response = client.post(
        "/transactions/",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "amount": 500,
            "transaction_type": "Expense",
            "category_id": 1,
            "describe": "Food Purchase",
            "transaction_date": "2026-12-15"
        }
    )

    assert response.status_code == 200
    assert response.json()["message"] == "Transaction added successfully"

def test_get_transaction_history(client):

    client.post(
        "/auth/register",
        json={
            "name": "History User",
            "email": "history@example.com",
            "password": "password123"
        }
    )

    login_response = client.post(
        "/auth/login",
        json={
            "email": "history@example.com",
            "password": "password123"
        }
    )

    token = login_response.json()["access_token"]

    client.post(
        "/transactions/",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "amount": 1000,
            "transaction_type": "Expense",
            "category_id": 1,
            "describe": "Shopping",
            "transaction_date": "2026-12-15"
        }
    )

    response = client.get(
        "/transactions/",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["describe"] == "Shopping"

def test_transaction_summary(client):

    client.post(
        "/auth/register",
        json={
            "name": "Summary User",
            "email": "summary@example.com",
            "password": "password123"
        }
    )

    login_response = client.post(
        "/auth/login",
        json={
            "email": "summary@example.com",
            "password": "password123"
        }
    )

    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Add income
    client.post(
        "/transactions/",
        headers=headers,
        json={
            "amount": 5000,
            "transaction_type": "Income",
            "category_id": 1,
            "describe": "Salary",
            "transaction_date": "2026-12-15"
        }
    )

    # Add expense
    client.post(
        "/transactions/",
        headers=headers,
        json={
            "amount": 1000,
            "transaction_type": "Expense",
            "category_id": 1,
            "describe": "Food",
            "transaction_date": "2026-12-15"
        }
    )

    response = client.get(
        "/transactions/summary",
        headers=headers
    )

    assert response.status_code == 200

    summary = response.json()

    assert float(summary["total_income"]) == 5000
    assert float(summary["total_expenses"]) == 1000
    assert float(summary["balance"]) == 4000
def test_update_transaction(client):

    client.post(
        "/auth/register",
        json={
            "name": "Update User",
            "email": "update@example.com",
            "password": "password123"
        }
    )

    login_response = client.post(
        "/auth/login",
        json={
            "email": "update@example.com",
            "password": "password123"
        }
    )

    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    create_response = client.post(
        "/transactions/",
        headers=headers,
        json={
            "amount": 500,
            "transaction_type": "Expense",
            "category_id": 1,
            "describe": "Groceries",
            "transaction_date": "2026-12-15"
        }
    )

    transaction_id = create_response.json()["transaction_id"]

    update_response = client.put(
        f"/transactions/{transaction_id}",
        headers=headers,
        json={
            "amount": 800,
            "describe": "Monthly Groceries"
        }
    )

    assert update_response.status_code == 200
    assert update_response.json()["message"] == "Transaction updated successfully"

    history_response = client.get(
        "/transactions/",
        headers=headers
    )

    transaction = history_response.json()[0]

    assert float(transaction["amount"]) == 800
    assert transaction["describe"] == "Monthly Groceries"

def test_delete_transaction(client):

    client.post(
        "/auth/register",
        json={
            "name": "Delete User",
            "email": "delete@example.com",
            "password": "password123"
        }
    )

    login_response = client.post(
        "/auth/login",
        json={
            "email": "delete@example.com",
            "password": "password123"
        }
    )

    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    create_response = client.post(
        "/transactions/",
        headers=headers,
        json={
            "amount": 500,
            "transaction_type": "Expense",
            "category_id": 1,
            "describe": "Test Delete",
            "transaction_date": "2026-12-15"
        }
    )

    transaction_id = create_response.json()["transaction_id"]

    delete_response = client.delete(
        f"/transactions/{transaction_id}",
        headers=headers
    )

    assert delete_response.status_code == 200
    assert delete_response.json()["message"] == "Transaction deleted successfully"

    history_response = client.get(
        "/transactions/",
        headers=headers
    )

    assert history_response.status_code == 200
    assert len(history_response.json()) == 0

def test_unauthorized_transaction_access(client):

    response = client.get("/transactions/")

    assert response.status_code in [401, 403]

def test_multi_user_data_isolation(client):

    # Register User A
    client.post(
        "/auth/register",
        json={
            "name": "User A",
            "email": "usera@example.com",
            "password": "password123"
        }
    )

    # Register User B
    client.post(
        "/auth/register",
        json={
            "name": "User B",
            "email": "userb@example.com",
            "password": "password123"
        }
    )

    # Login User A
    login_a = client.post(
        "/auth/login",
        json={
            "email": "usera@example.com",
            "password": "password123"
        }
    )

    token_a = login_a.json()["access_token"]
    headers_a = {"Authorization": f"Bearer {token_a}"}

    # Login User B
    login_b = client.post(
        "/auth/login",
        json={
            "email": "userb@example.com",
            "password": "password123"
        }
    )

    token_b = login_b.json()["access_token"]
    headers_b = {"Authorization": f"Bearer {token_b}"}

    # User A creates a transaction
    create_response = client.post(
        "/transactions/",
        headers=headers_a,
        json={
            "amount": 2000,
            "transaction_type": "Expense",
            "category_id": 1,
            "describe": "Private Expense",
            "transaction_date": "2026-12-15"
        }
    )

    transaction_id = create_response.json()["transaction_id"]

    # User B tries to view User A's transactions
    history_response = client.get(
        "/transactions/",
        headers=headers_b
    )

    assert history_response.status_code == 200
    assert len(history_response.json()) == 0

    # User B tries to update User A's transaction
    update_response = client.put(
        f"/transactions/{transaction_id}",
        headers=headers_b,
        json={"amount": 3000}
    )

    assert update_response.status_code == 404

def test_invalid_transaction_amount(client):

    client.post(
        "/auth/register",
        json={
            "name": "Invalid User",
            "email": "invalid@example.com",
            "password": "password123"
        }
    )

    login_response = client.post(
        "/auth/login",
        json={
            "email": "invalid@example.com",
            "password": "password123"
        }
    )

    token = login_response.json()["access_token"]

    response = client.post(
        "/transactions/",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "amount": -500,
            "transaction_type": "Expense",
            "category_id": 1,
            "describe": "Invalid Amount",
            "transaction_date": "2026-12-15"
        }
    )

    assert response.status_code == 422

def test_invalid_transaction_type(client):

    client.post(
        "/auth/register",
        json={
            "name": "Invalid Type User",
            "email": "invalidtype@example.com",
            "password": "password123"
        }
    )

    login_response = client.post(
        "/auth/login",
        json={
            "email": "invalidtype@example.com",
            "password": "password123"
        }
    )

    token = login_response.json()["access_token"]

    response = client.post(
        "/transactions/",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "amount": 500,
            "transaction_type": "Transfer",
            "category_id": 1,
            "describe": "Invalid Type",
            "transaction_date": "2026-12-15"
        }
    )

    assert response.status_code == 422

def test_user_cannot_delete_another_users_transaction(client):

    # Register two users
    client.post(
        "/auth/register",
        json={
            "name": "Owner",
            "email": "owner@example.com",
            "password": "password123"
        }
    )

    client.post(
        "/auth/register",
        json={
            "name": "Other User",
            "email": "other@example.com",
            "password": "password123"
        }
    )

    # Login as Owner
    login_a = client.post(
        "/auth/login",
        json={
            "email": "owner@example.com",
            "password": "password123"
        }
    )

    headers_a = {
        "Authorization": f"Bearer {login_a.json()['access_token']}"
    }

    # Login as Other User
    login_b = client.post(
        "/auth/login",
        json={
            "email": "other@example.com",
            "password": "password123"
        }
    )

    headers_b = {
        "Authorization": f"Bearer {login_b.json()['access_token']}"
    }

    # Owner creates a transaction
    create_response = client.post(
        "/transactions/",
        headers=headers_a,
        json={
            "amount": 1500,
            "transaction_type": "Expense",
            "category_id": 1,
            "describe": "Owner Private Expense",
            "transaction_date": "2026-12-15"
        }
    )

    transaction_id = create_response.json()["transaction_id"]

    # Other User tries to delete Owner's transaction
    delete_response = client.delete(
        f"/transactions/{transaction_id}",
        headers=headers_b
    )

    assert delete_response.status_code == 404

def test_update_nonexistent_transaction(client):

    client.post(
        "/auth/register",
        json={
            "name": "Missing User",
            "email": "missing@example.com",
            "password": "password123"
        }
    )

    login_response = client.post(
        "/auth/login",
        json={
            "email": "missing@example.com",
            "password": "password123"
        }
    )

    token = login_response.json()["access_token"]

    response = client.put(
        "/transactions/99999",
        headers={"Authorization": f"Bearer {token}"},
        json={"amount": 1000}
    )

    assert response.status_code == 404

def test_delete_nonexistent_transaction(client):

    client.post(
        "/auth/register",
        json={
            "name": "Delete Missing User",
            "email": "deletemissing@example.com",
            "password": "password123"
        }
    )

    login_response = client.post(
        "/auth/login",
        json={
            "email": "deletemissing@example.com",
            "password": "password123"
        }
    )

    token = login_response.json()["access_token"]

    response = client.delete(
        "/transactions/99999",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 404
