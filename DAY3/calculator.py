num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

ask = int(input("Please Enter Your Choice : \n1 for Addition, \n2 for Subtraction, \n3 for Multiplication, \n4 for Division : "))

match ask:
    case 1:
        result = num1 + num2
        print(f'{result}')

    case 2:
            result = num1 - num2
            print(f'{result}')

    case 3:
            result = num1 * num2
            print(f'{result}')

    case 4:
            result = num1 / num2
            print(f'{result}')
                                 
    
    case default:
        print("You have entered an invalid input.")        