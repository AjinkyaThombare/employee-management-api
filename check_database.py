
import sqlite3

# Connect to database
connection = sqlite3.connect("employees.db")

# Create cursor
cursor = connection.cursor()

# Check available tables
cursor.execute(
    "SELECT name FROM sqlite_master WHERE type='table'"
)

# Display table names
tables = cursor.fetchall()

print("Available tables:", tables)

# Close connection
connection.close()
