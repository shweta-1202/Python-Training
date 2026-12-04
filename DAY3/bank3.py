def deposit (amount,balance):
    if amount <= 0:
        print("Please Enter a valid amount to Deposit : ")
    else:
        balance += amount
        print(f'\nRs {amount} has been sucessfully credited to your account ')
        print(f'\nCurrent Balance is {balance}')


def withdraw (withdraw,balance):
    if withdraw <=0:
        print("Please Enter a valid amaount to withdraw : ") 
    else:
        if balance - withdraw >= min_balance:
            print("Withdraw declined ! you maye use up your minimum balance\n")
        else:
            balance -= withdraw
            print(f'Rs {withdraw} has been sucessfully debited from your account')
            print(f'Current Balance is {balance}')

def check_balance (balance):
    print(f'Your Current Balance : {balance}\n') 



balance = 10000
min_balance = 2000 
isRunning = True 

while isRunning :
    ask = int(input("\n1.Balance  \n2.Deposit  \n3.Withdraw  \n4.Exit: "))

    match ask:

        case 1:
            check_balance(balance)

        case 2 : 
            amount = int(input("Please enter the amount you want to deposit : "))  
            deposit(amount,balance)
        case 3 : 
            wdw = int(input("Please Enter the amount you want to withdraw :"))
            withdraw(wdw,balance)
        case 4 : 
            print("Thankyou for choosing this bank !")
            isRunning = False           