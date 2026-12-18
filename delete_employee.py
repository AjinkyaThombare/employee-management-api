
import sqlite3

# Connect to database
connection = sqlite3.connect("employees.db")

# Create cursor
cursor = connection.cursor()

# Delete employee ID 103
cursor.execute("""
    DELETE FROM employees
    WHERE employee_id = ?
""", (103,))

# Save changes
connection.commit()

# Check deletion
if cursor.rowcount > 0:
    print("Employee deleted successfully!")
else:
    print("Employee not found!")

# Close connection
connection.close()
