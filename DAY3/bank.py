balance = 100001
min_balance = 2000


isRunning = True

while isRunning:
    ask = int(input("Welcome to the Bank !! \nPress 1 to Withdraw \nPress 2 to Deposit \nPress 3 to Check Balance \nPress 4 to Exit \n  : "))

    match ask:
        case 1:
            withdraw = int(input("Enter the amount you want to withdraw: "))
            
            if (withdraw <= 0):
                    print("You have entered an invalid input.\n")
            
            else :    
            
                if (balance - withdraw <= min_balance):
                    print("Card Declined ! you may use up your minimum balance\n")
                else:
                    balance = balance - withdraw
                    print(f'Your remaining balance is {balance}\n') 

        case 2:
            deposit = int(input("Enter the amount you want to deposit: "))
            
            if (deposit <= 0):
                    print("You have entered an invalid input.")
            
            else :    
                balance = balance + deposit
                print(f'Your remaining balance is {balance}\n')

        case 3:
            print(f'Your remaining balance is {balance}\n')

        case 4:
            print("Thankyou for using our Bank. See you soon !!\n")    
            isRunning = False
