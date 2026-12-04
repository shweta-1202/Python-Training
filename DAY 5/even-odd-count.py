num_list=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10,25,26,85,69,99]
even_count=0
odd_count=0
for num in num_list:
    if num%2==0:
        even_count+=1
    else:
     odd_count+=1

print(f'Number of odd numbers: {odd_count}')
print(f'Number of even numbers: {even_count}')