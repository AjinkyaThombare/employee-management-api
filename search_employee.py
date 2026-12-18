
import sqlite3

# Connect to database
connection = sqlite3.connect("employees.db")

# Create cursor
cursor = connection.cursor()

# Ask user for employee ID
employee_id = int(input("Enter Employee ID: "))

# Search employee using SQL
cursor.execute(
    "SELECT * FROM employees WHERE employee_id = ?",
    (employee_id,)
)

# Fetch one matching record
employee = cursor.fetchone()

# Display result
if employee:
    print("Employee Found!")
    print("Employee ID:", employee[0])
    print("Name:", employee[1])
    print("Department:", employee[2])
    print("Salary:", employee[3])
else:
    print("Employee not found!")

# Close connection
connection.close()
