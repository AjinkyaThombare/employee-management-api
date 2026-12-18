
import sqlite3

# Connect to database
connection = sqlite3.connect("employees.db")

# Create cursor
cursor = connection.cursor()

# Update Rahul's salary
cursor.execute("""
    UPDATE employees
    SET salary = ?
    WHERE employee_id = ?
""", (50000, 101))

# Save changes
connection.commit()

# Check whether a record was updated
if cursor.rowcount > 0:
    print("Employee salary updated successfully!")
else:
    print("Employee not found!")

# Close connection
connection.close()
