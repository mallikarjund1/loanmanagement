from database import conn,cursor

name = input("Enter Name: ")
phone = input("Enter Phone: ")
email = input("Enter Email: ")
address = input("Enter Address: ")

query = """
INSERT INTO customers
(customer_name,phone,email,address)
VALUES(%s,%s,%s,%s)
"""

cursor.execute(query,(name,phone,email,address))
conn.commit()

print("Customer Added Successfully")
