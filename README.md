# Employee Management REST API

A RESTful Employee Management System developed using **Python, FastAPI, and SQLite**. This project demonstrates API development, database integration, input validation, exception handling, and automated testing.

## 1. Project Overview

The Employee Management API allows organizations to manage employee records through REST API endpoints.

### Business Problem

Organizations need a reliable way to create, retrieve, update, and delete employee records. This application provides a simple backend solution for these operations.

## 2. Technologies Used

- Python 3.10
- FastAPI
- SQLite
- Pydantic
- Uvicorn
- Pytest
- HTTPX
- Git and GitHub

## 3. Features

- Add new employees
- View all employees
- Retrieve employee details by ID
- Update employee information
- Delete employee records
- Validate employee input
- Handle duplicate employee records
- Store records in SQLite
- Automated API testing

## 4. Architecture

Client / User  
↓  
FastAPI Application  
↓  
API Endpoints  
↓  
Pydantic Validation  
↓  
SQLite Database  
↓  
JSON Response

## 5. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/employees` | Get all employees |
| GET | `/employees/{employee_id}` | Get employee by ID |
| POST | `/employees` | Add employee |
| PUT | `/employees/{employee_id}` | Update employee |
| DELETE | `/employees/{employee_id}` | Delete employee |

## 6. Installation and Setup

### Clone the repository

```bash
git clone https://github.com/AjinkyaThombare/employee-management-api.git
cd employee-management-api
```

### Create a virtual environment

```bash
python -m venv venv
```

### Activate virtual environment

Windows PowerShell:

```powershell
venv\Scripts\activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Start the application

```bash
uvicorn main:app --reload
```

Application URL:

`http://127.0.0.1:8000`

Swagger API documentation:

`http://127.0.0.1:8000/docs`

## 7. Automated Testing

Run the test suite:

```bash
python -m pytest -v
```

Run tests with coverage:

```bash
python -m pytest -v --cov=main --cov-branch --cov-report=term-missing
```

### Test Results

- Total tests: 20
- Passed: 20
- Failed: 0
- Main application coverage: 100%

## 8. Database

The application uses SQLite to store employee information.

Employee fields:

- Employee ID
- Name
- Department
- Salary

The database file is generated locally when the application initializes.

## 9. Future Improvements

- JWT authentication and authorization
- Role-based access control
- Pagination and filtering
- Logging and monitoring
- Docker deployment
- CI/CD integration using GitHub Actions
- Frontend integration

## 10. Author

**Ajinkya Thombare**

GitHub: https://github.com/AjinkyaThombare

---

*Developed as part of a hands-on Software Development and Corporate Trainer practical project.*