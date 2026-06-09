from database import cursor

def login():

    print("\n==== LOGIN PAGE ====")

    username = input("Enter Username: ")
    password = input("Enter Password: ")

    query = """
    SELECT * FROM users
    WHERE username=%s AND password=%s
    """

    cursor.execute(query, (username, password))
    result = cursor.fetchone()

    if result:
        print("Login Successful ✅")
        return True
    else:
        print("Invalid Credentials ❌")
        return False
