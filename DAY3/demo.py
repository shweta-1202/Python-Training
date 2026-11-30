'''print("Hello Shweta")'''

'''
a=10
b=20
print("Greatest Number",max(a,b,))
'''


#Eligibility check for voting
'''age = int(input("Enter your age: "))
if age >= 18:
    print("Allowed")
else:
    print("Not Allowed")'''
    
    
#using Another method
'''age = int(input("Enter your age: "))
criteria = 18
if(age >= criteria):
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")'''
    

 #balance checking
'''min_bal = 5000
balance = 8000

withdraw = int(input("Enter withdrawal amount: "))
remaining = balance - withdraw
if remaining >= min_bal:
    print("Withdrawal Successful")
    print("Remaining Balance:", remaining)
else:
    print("Insufficient Balance")'''
   
 #another way
'''min_balance = 5000;
curr_balance = int(input("Enter your current balance:"));
withdraw_amt = int(input("Enter the amount you want to withdraw:"));
if(withdraw_amt > curr_balance):
    print("Insufficient balance");
elif(curr_balance - withdraw_amt < min_balance):
    print("insufficient balance,you need to maintain a minimum balance of",min_balance);
else:
    balance = curr_balance - withdraw_amt;
print("your current balance is:",balance);'''
    
    
    #for negative value
'''min_bal = 5000
balance = 8000

withdraw = int(input("Enter withdrawal amount: "))

if withdraw <= 0:
    print("Invalid Amount")

else:
    remaining = balance - withdraw

    if remaining >= min_bal:
        print("Withdrawal Successful")
        print("Remaining Balance:", remaining)
    else:
        print("Insufficient Balance")'''
    
    
 #calculator code       
'''num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = int(input("Enter your choice (1-4): "))

if choice == 1:
    print("Addition =", num1 + num2)

elif choice == 2:
    print("Subtraction =", num1 - num2)

elif choice == 3:
    print("Multiplication =", num1 * num2)

elif choice == 4:
    if num2 != 0:
        print("Division =", num1 / num2)
    else:
        print("Cannot divide by zero")

else:
    print("Invalid choice")'''