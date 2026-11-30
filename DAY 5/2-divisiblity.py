num_list = [10,22, 25, 66 ,60, 100, 35,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20]
list_two= []

for num in num_list:
    if num % 2 == 0:
        print(f'{num} is divisible by 2')
        list_two.append(num)
    else:
        print(f'{num} is not divisible by 2')


list_two = set(list_two)        

print(f'The numbers divisible by 5 are: {list_two}')