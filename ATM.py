#PAYTM MANAGEMENT SYSTEM
balance = 5000
password = "1234"

print("===== PAYTM MANAGEMENT SYSTEM =====")
print("1. English")
print("2. Hindi")
print("3. Urdu")

lang = input("Select Language: ")

while True:
    print("\n----- MENU -----")
    print("1. Balance Details")
    print("2. Cash Withdrawal")
    print("3. Change Password")
    print("4. Help")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        print("Available Balance = ₹", balance)

    elif choice == "2":
        amount = int(input("Enter Amount: ₹"))
        if amount <= balance:
            balance -= amount
            print("Withdrawal Successful")
            print("Remaining Balance = ₹", balance)
        else:
            print("Insufficient Balance")

    elif choice == "3":
        old = input("Enter Old Password: ")
        if old == password:
            password = input("Enter New Password: ")
            print("Password Changed Successfully")
        else:
            print("Wrong Password")

    elif choice == "4":
        print("Help:")
        print("Use menu options to check balance, withdraw cash, and change password.")

    elif choice == "5":
        print("Thank You !")
        break

    else:
        print("Invalid Choice")
