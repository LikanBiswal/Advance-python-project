accounts = {}
def create_account():
    acc_no = input("Enter Account Number: ")

    if acc_no in accounts:
        print("Account already exists!")
        return

    name = input("Enter Account Holder Name: ")
    pin = input("Set 4-digit PIN: ")
    balance = float(input("Enter Initial Balance: "))

    accounts[acc_no] = {
        "name": name,
        "pin": pin,
        "balance": balance
    }

    print("Account created successfully!\n")

def login():
    acc_no = input("Enter Account Number: ")
    pin = input("Enter PIN: ")

    if acc_no in accounts and accounts[acc_no]["pin"] == pin:
        print(f"\nWelcome {accounts[acc_no]['name']}!")
        account_menu(acc_no)
    else:
        print("Invalid Account Number or PIN!\n")

def account_menu(acc_no):
    while True:
        print("\n---- ATM Menu ----")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Logout")

        choice = input("Enter your choice: ")

        if choice == '1':
            print("Available Balance:", accounts[acc_no]["balance"])

        elif choice == '2':
            amount = float(input("Enter deposit amount: "))
            accounts[acc_no]["balance"] += amount
            print("Amount deposited successfully!")

        elif choice == '3':
            amount = float(input("Enter withdrawal amount: "))
            if amount <= accounts[acc_no]["balance"]:
                accounts[acc_no]["balance"] -= amount
                print("Please collect your cash.")
            else:
                print("Insufficient balance!")

        elif choice == '4':
            print("Logged out successfully!\n")
            break

        else:
            print("Invalid choice!")
while True:
    print("\n===== ATM SYSTEM =====")
    print("1. Create Account")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        create_account()

    elif choice == '2':
        login()

    elif choice == '3':
        print("Thank you for using ATM!")
        break

    else:
        print("Invalid choice! Please try again.")