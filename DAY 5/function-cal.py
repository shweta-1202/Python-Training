def add (a,b):
    return a + b

def subtract (a,b):
    return a - b

def multiply(a,b):
    return a*b

def divide(a,b):
    return a/b


num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

ask = int(input("Enter 1 for addition, 2 for subtraction, 3 for multiplication, and 4 for division: "))

match ask:
    case 1:
        result = add(num1, num2)
    case 2:
        result = subtract(num1, num2)
    case 3:
        result = multiply(num1, num2)
    case 4:
        result = divide(num1, num2)

print("The result is:", result)