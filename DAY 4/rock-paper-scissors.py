#Rock-paper-scissors 
import random
import time

isRunning = True 

while isRunning:
    try:
        options = ["rock","paper","scissors"]

        ask = int(input("Press 1: Rock \n 2: Paper\n 3: Scissors\n 4: Press Q to Quit\n :"))

        user_choice = options[ask-1]
        print("\n Computer is making its choice ...")
        computer_choice = random.choice(options)
        time.sleep(3)
        print(f"\n Computer has made its choice {computer_choice}")



        if user_choice == computer_choice:
            print("It's a tie!")    
        elif (user_choice == "rock" and computer_choice == "scissors") or (user_choice == "paper" and computer_choice == "rock") or (user_choice == "scissors" and computer_choice == "paper"):
            print("You win!")
        else:
            print("Computer wins!")
    except ValueError:
        isRunning = False

