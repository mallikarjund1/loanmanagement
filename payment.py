from database import conn, cursor
from datetime import date

def make_payment():

    emi_id = int(input("EMI ID: "))
    amount = float(input("Amount Paid: "))

    query = """
    INSERT INTO payments
    (emi_id, payment_date, amount_paid)

    VALUES (%s,%s,%s)
    """

    cursor.execute(query,
                   (emi_id,
                    date.today(),
                    amount))

    conn.commit()

    print("Payment Recorded")
