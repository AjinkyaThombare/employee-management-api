
import sqlite3

# Connect to the database
connection = sqlite3.connect("employees.db")

# Create a cursor
cursor = connection.cursor()

# Create employees table
cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    employee_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    department TEXT NOT NULL,
    salary REAL NOT NULL
)
""")

# Save database changes
connection.commit()

# Close connection
connection.close()

print("Database and employees table created successfully!")
