num_list = input("Enter the numbers you want to check the divisibility: ")
num_list = list(map(int,num_list.split()))

for num in num_list:
    if num % 5 == 0:
        print(f'{num} is divisible by 5')
    else:
        print(f'{num} is not divisible by 5')