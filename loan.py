from database import conn,cursor

cid = int(input("Customer ID: "))
amount = float(input("Loan Amount: "))
rate = float(input("Interest Rate: "))
months = int(input("Tenure (Months): "))

query = """
INSERT INTO loans
(customer_id,loan_amount,
interest_rate,tenure_months,
loan_status)
VALUES(%s,%s,%s,%s,'Approved')
"""

cursor.execute(query,
               (cid,amount,
                rate,months))

conn.commit()

print("Loan Approved")
