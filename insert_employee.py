
import sqlite3

# Connect to database
connection = sqlite3.connect("employees.db")

# Create cursor
cursor = connection.cursor()

# Insert employee records
employees = [
    (101, "Rahul", "AI", 45000),
    (102, "Priya", "HR", 40000),
    (103, "Amit", "Testing", 38000)
]

cursor.executemany("""
    INSERT INTO employees
    (employee_id, name, department, salary)
    VALUES (?, ?, ?, ?)
""", employees)

# Save changes
connection.commit()

print("Three employees inserted successfully!")

# Close connection
connection.close()
