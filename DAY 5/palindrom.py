num = int(input("Enter the number you want to reverse: "))
rev = 0 
temp = num 
while num > 0 : 
    digit = num % 10
    rev = rev*10  + digit
    num = num // 10

print("The reversed number is:", rev)

if temp == rev:
    print(f'{temp} is a palindrome number')
else:
    print(f'{temp} is not a palindrome number')