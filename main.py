import login
import customer
import loan
import emi
import payment
import report


if login.login():

    while True:

        print("\n===== LOAN MANAGEMENT SYSTEM =====")

        print("1. Add Customer")
        print("2. Apply Loan")
        print("3. Calculate EMI")
        print("4. Make Payment")
        print("5. View Customers")
        print("6. Exit")

        choice = int(input("Enter Choice: "))

        if choice == 1:
            customer.add_customer()

        elif choice == 2:
            loan.apply_loan()

        elif choice == 3:
            emi.calculate_emi()

        elif choice == 4:
            payment.make_payment()

        elif choice == 5:
            report.view_customers()

        elif choice == 6:
            print("Thank You")
            break

        else:
            print("Invalid Choice")
