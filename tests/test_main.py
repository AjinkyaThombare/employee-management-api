
import pytest
from fastapi.testclient import TestClient
import main


@pytest.fixture
def client(tmp_path):
    # Create a separate temporary database
    test_database = tmp_path / "test_employees.db"

    # Create the employees table
    with main.get_db(test_database) as conn:
        conn.execute("""
            CREATE TABLE employees (
                employee_id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                department TEXT NOT NULL,
                salary REAL NOT NULL
            )
        """)

    # Temporarily use the test database
    original_database = main.DATABASE
    main.DATABASE = test_database

    try:
        with TestClient(main.app) as test_client:
            yield test_client
    finally:
        main.DATABASE = original_database


# Test 1: Check homepage
def test_homepage(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["message"] == "Welcome to Employee Management System"


# Test 2: Check all employees
def test_get_all_employees(client):
    response = client.get("/employees")

    assert response.status_code == 200
    assert response.json() == []

# Test 3: Create a new employee
def test_add_employee(client):
    employee_data = {
        "employee_id": 501,
        "name": "Ajay",
        "department": "AI",
        "salary": 45000
    }

    response = client.post("/employees", json=employee_data)

    assert response.status_code == 201
    assert response.json()["message"] == "Employee added successfully"
    assert response.json()["employee"]["employee_id"] == 501

# Test 4: Prevent duplicate employee IDs
def test_add_duplicate_employee(client):
    employee_data = {
        "employee_id": 502,
        "name": "Rahul",
        "department": "IT",
        "salary": 40000
    }

    # First request should succeed
    first_response = client.post(
        "/employees",
        json=employee_data
    )

    assert first_response.status_code == 201

    # Second request uses the same employee ID
    second_response = client.post(
        "/employees",
        json=employee_data
    )

    assert second_response.status_code == 409
    assert second_response.json()["detail"] == "Employee ID already exists"

# Test 5: Reject negative salary
def test_add_employee_negative_salary(client):
    employee_data = {
        "employee_id": 503,
        "name": "Kiran",
        "department": "Testing",
        "salary": -5000
    }

    response = client.post(
        "/employees",
        json=employee_data
    )

    assert response.status_code == 422

# Test 6: Update an employee
def test_update_employee(client):

    # First create an employee
    employee_data = {
        "employee_id": 601,
        "name": "Rohan",
        "department": "IT",
        "salary": 35000
    }

    create_response = client.post(
        "/employees",
        json=employee_data
    )

    assert create_response.status_code == 201

    # Prepare updated information
    updated_data = {
        "name": "Rohan Sharma",
        "department": "AI",
        "salary": 55000
    }

    # Send PUT request
    response = client.put(
        "/employees/601",
        json=updated_data
    )

    assert response.status_code == 200
    assert response.json()["employee"]["name"] == "Rohan Sharma"
    assert response.json()["employee"]["department"] == "AI"
    assert response.json()["employee"]["salary"] == 55000

# Test 7: Update nonexistent employee
def test_update_nonexistent_employee(client):

    updated_data = {
        "name": "Unknown Employee",
        "department": "IT",
        "salary": 40000
    }

    response = client.put(
        "/employees/999",
        json=updated_data
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Employee not found"

# Test 8: Delete an existing employee
def test_delete_employee(client):

    # First create an employee
    employee_data = {
        "employee_id": 701,
        "name": "Neha",
        "department": "HR",
        "salary": 35000
    }

    create_response = client.post(
        "/employees",
        json=employee_data
    )

    assert create_response.status_code == 201

    # Delete the employee
    response = client.delete("/employees/701")

    assert response.status_code == 200
    assert response.json()["message"] == "Employee deleted successfully"

    # Verify employee no longer exists
    get_response = client.get("/employees/701")

    assert get_response.status_code == 404

# Test 9: Delete nonexistent employee
def test_delete_nonexistent_employee(client):

    response = client.delete("/employees/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Employee not found"

# Test 10: Get employee by ID
def test_get_employee_by_id(client):

    # First create an employee
    employee_data = {
        "employee_id": 801,
        "name": "Sneha",
        "department": "AI",
        "salary": 50000
    }

    create_response = client.post(
        "/employees",
        json=employee_data
    )

    assert create_response.status_code == 201

    # Retrieve employee using ID
    response = client.get("/employees/801")

    assert response.status_code == 200
    assert response.json()["employee_id"] == 801
    assert response.json()["name"] == "Sneha"
    assert response.json()["department"] == "AI"

# Test 11: Get nonexistent employee
def test_get_nonexistent_employee(client):

    response = client.get("/employees/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Employee not found"

# Test 12: Reject zero salary
def test_add_employee_zero_salary(client):

    employee_data = {
        "employee_id": 901,
        "name": "Vikram",
        "department": "IT",
        "salary": 0
    }

    response = client.post(
        "/employees",
        json=employee_data
    )

    assert response.status_code == 422

# Test 13: Reject missing mandatory field
def test_add_employee_missing_field(client):

    employee_data = {
        "employee_id": 1001,
        "name": "Amit",
        "department": "IT"
        # Salary is missing
    }

    response = client.post(
        "/employees",
        json=employee_data
    )

    assert response.status_code == 422

# Test 14: Reject employee name shorter than minimum length
def test_add_employee_invalid_name_length(client):

    employee_data = {
        "employee_id": 1002,
        "name": "A",
        "department": "IT",
        "salary": 35000
    }

    response = client.post(
        "/employees",
        json=employee_data
    )

    assert response.status_code == 422

# Test 15: Reject invalid department length
def test_add_employee_invalid_department_length(client):

    employee_data = {
        "employee_id": 1003,
        "name": "Kiran",
        "department": "A",
        "salary": 35000
    }

    response = client.post(
        "/employees",
        json=employee_data
    )

    assert response.status_code == 422
def test_add_employee_negative_id(client):

    employee_data = {
        "employee_id": -1004,
        "name": "Rohit",
        "department": "IT",
        "salary": 40000
    }

    response = client.post(
        "/employees",
        json=employee_data
    )

    assert response.status_code == 422

# Test 17: Reject negative salary during employee update
def test_update_employee_negative_salary(client):

    # First create an employee
    employee_data = {
        "employee_id": 1701,
        "name": "Ankit",
        "department": "IT",
        "salary": 40000
    }

    create_response = client.post(
        "/employees",
        json=employee_data
    )

    assert create_response.status_code == 201

    # Try updating with negative salary
    updated_data = {
        "name": "Ankit",
        "department": "IT",
        "salary": -5000
    }

    response = client.put(
        "/employees/1701",
        json=updated_data
    )

    assert response.status_code == 422

    # Verify original salary remains unchanged
    get_response = client.get("/employees/1701")

    assert get_response.status_code == 200
    assert get_response.json()["salary"] == 40000

# Test 18: Reject invalid employee ID type
def test_add_employee_invalid_id_type(client):

    employee_data = {
        "employee_id": "ABC",
        "name": "Rahul",
        "department": "IT",
        "salary": 40000
    }

    response = client.post(
        "/employees",
        json=employee_data
    )

    assert response.status_code == 422

