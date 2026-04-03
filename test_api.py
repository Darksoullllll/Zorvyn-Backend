import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

# AUTHENTICATION & ROLE HEADER TESTS (EDGE CASES)


def test_missing_role_header():
    """Test that requests without x-role header fail gracefully with 422"""
    response = client.get("/users/")
    assert response.status_code == 422

def test_invalid_role_header():
    """Test that passing an unknown role returns 400 Bad Request"""
    response = client.get("/users/", headers={"x-role": "invalid_role"})
    assert response.status_code == 400
    assert response.json() == {"detail": "Invalid role"}

def test_insufficient_permissions_viewer():
    """Test that viewer role is forbidden from accessing admin endpoints"""
    response = client.get("/users/", headers={"x-role": "viewer"})
    assert response.status_code == 403
    assert response.json() == {"detail": "Forbidden"}



# USERS API TESTS

def test_create_user_success():
    """Test standard valid user creation for admins"""
    payload = {
        "name": "Test User",
        "email": "test@example.com",
        "password": "hashedpassword123",
        "role": "analyst",
        "status": True
    }
    response = client.post("/users/", json=payload, headers={"x-role": "admin"})
    assert response.status_code == 200
    assert "User created successfully" in response.json().get("message", "")

def test_create_user_forbidden_analyst():
    """Test that analysts cannot create users"""
    payload = {
        "name": "Test User 2",
        "email": "test2@example.com",
        "password": "hashedpassword123",
        "role": "viewer",
        "status": True
    }
    response = client.post("/users/", json=payload, headers={"x-role": "analyst"})
    assert response.status_code == 403

def test_create_user_validation_error():
    """Test Pydantic validation when payload is missing required schema fields"""
    payload = {
        "name": "Invalid User"
    }
    response = client.post("/users/", json=payload, headers={"x-role": "admin"})
    assert response.status_code == 422

def test_get_users():
    """Test retrieving all users"""
    response = client.get("/users/", headers={"x-role": "admin"})
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_update_user_role():
    """Test updating user role payload"""
    payload = {
        "id": 1,
        "name": "Updated Role User",
        "email": "test@example.com",
        "role": "viewer"
    }
    response = client.put("/users/1/role", json=payload, headers={"x-role": "admin"})
    assert response.status_code == 200
    assert "updated successfully" in response.json().get("message", "")

def test_update_user_status():
    """Test updating user status payload"""
    payload = {
        "id": 1,
        "name": "Updated Status User",
        "email": "test@example.com",
        "status": False
    }
    response = client.put("/users/1/status", json=payload, headers={"x-role": "admin"})
    assert response.status_code == 200



# RECORDS API TESTS

def test_create_record_success():
    """Test standard valid record creation"""
    payload = {
        "amount": 100.50,
        "type": "income",
        "category": "Salary",
        "description": "Weekly pay",
        "date": "2026-04-10"
    }
    response = client.post("/records/", json=payload, headers={"x-role": "admin"})
    assert response.status_code == 200

def test_create_record_invalid_type_error():
    """Test creating a record with invalid datatypes"""
    payload = {
        "amount": "not-a-number",
        "type": "income",
        "category": "Salary",
        "description": "Weekly pay",
        "date": "2026-04-10"
    }
    response = client.post("/records/", json=payload, headers={"x-role": "admin"})
    assert response.status_code == 422

def test_get_records_admin():
    """Test getting records with standard admin access"""
    response = client.get("/records/", headers={"x-role": "admin"})
    assert response.status_code == 200
    res_data = response.json()
    assert isinstance(res_data, list)
    assert res_data[0] == "Record found successfully"

def test_get_records_with_filters():
    """Test getting records while passing filters as query parameters"""
    response = client.get("/records/?type=income&category=Salary", headers={"x-role": "analyst"})
    assert response.status_code == 200

def test_update_record_success():
    """Test updating an existing record"""
    payload = {
        "id": 1,
        "amount": 200.0,
        "type": "income",
        "category": "Bonus",
        "description": "Performance Bonus",
        "date": "2026-04-01"
    }
    response = client.put("/records/1", json=payload, headers={"x-role": "admin"})
    assert response.status_code == 200

def test_delete_record_success():
    """Test gracefully deleting a record"""
    response = client.delete("/records/1", headers={"x-role": "admin"})
    assert response.status_code == 200

def test_delete_record_forbidden():
    """Test making sure analysts cannot delete records"""
    response = client.delete("/records/1", headers={"x-role": "analyst"})
    assert response.status_code == 403



# DASHBOARD API TESTS

def test_get_dashboard_summary():
    """Test default dashboard fetch"""
    response = client.get("/dashboard/summary", headers={"x-role": "viewer"})
    assert response.status_code == 200
    res_json = response.json()
    assert "totalIncome" in res_json
    assert "totalExpense" in res_json
    assert "netBalance" in res_json
    assert "categoryTotals" in res_json
    assert "monthlyTrends" in res_json

def test_get_dashboard_summary_with_filters():
    """Test dashboard fetch with applied edge-case querying restrictions"""
    response = client.get(
        "/dashboard/summary?start_date=2026-01-01&end_date=2026-12-31&type=income", 
        headers={"x-role": "admin"}
    )
    assert response.status_code == 200
    res_json = response.json()
    assert res_json["totalExpense"] == 0   # We filtered to just type=income!
