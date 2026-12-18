
import sqlite3
from pathlib import Path
from contextlib import contextmanager

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field, StringConstraints
from typing import Annotated
EmployeeName = Annotated[
    str,
    StringConstraints(
        strip_whitespace=True,
        min_length=2,
        max_length=50
    )
]

EmployeeDepartment = Annotated[
    str,
    StringConstraints(
        strip_whitespace=True,
        min_length=2,
        max_length=50
    )
]


# 1. Create FastAPI application
app = FastAPI(
    title="Employee Management API",
    description="Employee CRUD API using SQLite",
    version="2.0.0"
)


# 2. Database file location
DATABASE = Path(__file__).resolve().parent / "employees.db"


@contextmanager
def get_db(database_path=None):
    db_path = database_path or DATABASE

    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row

    

    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


# 4. Create table if it does not already exist
def init_db():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS employees (
                employee_id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                department TEXT NOT NULL,
                salary REAL NOT NULL
            )
        """)


init_db()


# 5. Employee data models
class Employee(BaseModel):
    employee_id: int = Field(gt=0)
    name: EmployeeName
    department: EmployeeDepartment
    salary: float = Field(gt=0)


class EmployeeUpdate(BaseModel):
    name: EmployeeName
    department: EmployeeDepartment
    salary: float = Field(gt=0)
# 6. HOME API
@app.get("/")
def home():
    return {
        "message": "Welcome to Employee Management System",
        "status": "Application is running",
        "database": "SQLite"
    }


# 7. GET ALL EMPLOYEES
@app.get("/employees")
def get_employees():
    with get_db() as conn:
        rows = conn.execute(
            "SELECT * FROM employees"
        ).fetchall()

        return [dict(row) for row in rows]


# 8. GET EMPLOYEE BY ID
@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):
    with get_db() as conn:
        employee = conn.execute(
            "SELECT * FROM employees WHERE employee_id = ?",
            (employee_id,)
        ).fetchone()

        if employee is None:
            raise HTTPException(
                status_code=404,
                detail="Employee not found"
            )

        return dict(employee)


# 9. ADD EMPLOYEE
@app.post(
    "/employees",
    status_code=status.HTTP_201_CREATED
)
def add_employee(employee: Employee):
    try:
        with get_db() as conn:
            conn.execute("""
                INSERT INTO employees
                (employee_id, name, department, salary)
                VALUES (?, ?, ?, ?)
            """, (
                employee.employee_id,
                employee.name,
                employee.department,
                employee.salary
            ))

        return {
            "message": "Employee added successfully",
            "employee": employee.model_dump()
        }

    except sqlite3.IntegrityError:
        raise HTTPException(
            status_code=409,
            detail="Employee ID already exists"
        )


# 10. UPDATE EMPLOYEE
@app.put("/employees/{employee_id}")
def update_employee(
    employee_id: int,
    updated_employee: EmployeeUpdate
):
    with get_db() as conn:
        cursor = conn.execute("""
            UPDATE employees
            SET name = ?,
                department = ?,
                salary = ?
            WHERE employee_id = ?
        """, (
            updated_employee.name,
            updated_employee.department,
            updated_employee.salary,
            employee_id
        ))

        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=404,
                detail="Employee not found"
            )

        updated_record = conn.execute(
            "SELECT * FROM employees WHERE employee_id = ?",
            (employee_id,)
        ).fetchone()

        return {
            "message": "Employee updated successfully",
            "employee": dict(updated_record)
        }


# 11. DELETE EMPLOYEE
@app.delete("/employees/{employee_id}")
def delete_employee(employee_id: int):
    with get_db() as conn:
        employee = conn.execute(
            "SELECT * FROM employees WHERE employee_id = ?",
            (employee_id,)
        ).fetchone()

        if employee is None:
            raise HTTPException(
                status_code=404,
                detail="Employee not found"
            )

        conn.execute(
            "DELETE FROM employees WHERE employee_id = ?",
            (employee_id,)
        )

        return {
            "message": "Employee deleted successfully",
            "employee": dict(employee)
        }
