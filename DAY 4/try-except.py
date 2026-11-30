balance = 8000
isrunning = True

def withdraw():
    global balance

    try:
        amount = float(input("Enter withdrawal amount: "))

        if amount > 0 and amount <= balance:
            balance = balance - amount
            print("Withdrawal Successful")
            print("Remaining Balance =", balance)
        else:
            print("Insufficient Balance or Invalid Amount")

    except ValueError:
        print("Please enter a valid number")


def deposit():
    global balance

    try:
        amount = float(input("Enter deposit amount: "))

        if amount > 0:
            balance = balance + amount
            print("Deposit Successful")
            print("Updated Balance =", balance)
        else:
            print("Invalid Amount")

    except ValueError:
        print("Please enter a valid number")


def show_balance():
    print("Current Balance =", balance)


def exit_atm():
    global isrunning
    print("Thank you for using ATM")
    isrunning = False


while isrunning:

    print("\n1. Withdraw")
    print("2. Deposit")
    print("3. Show Balance")
    print("4. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            withdraw()

        elif choice == 2:
            deposit()

        elif choice == 3:
            show_balance()

        elif choice == 4:
            exit_atm()

        else:
            print("Invalid Choice")

    except ValueError:
        print("Please enter a valid choice")