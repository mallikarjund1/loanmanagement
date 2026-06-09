import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="malli@123",
    database="loanmanagement"
)

cursor = conn.cursor()

print("Database Connected")
