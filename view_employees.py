    
import sqlite3

# Connect to database
connection = sqlite3.connect("employees.db")

# Create cursor
cursor = connection.cursor()

# Retrieve all employee records
cursor.execute("SELECT * FROM employees")

# Fetch all records
employees = cursor.fetchall()

# Display records
print("Employee Records:")

for employee in employees:
    print(employee)

# Close connection
connection.close()
