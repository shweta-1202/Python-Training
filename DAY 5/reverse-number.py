num=123
num_rev=0
while num>0:
    digit=num%10
    num_rev=num_rev*10+digit
    num=num//10
print("The reversed number is:", num_rev) 