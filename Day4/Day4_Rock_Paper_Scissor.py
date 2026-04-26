import random
print("Welcome to the Rock, Paper and Scissor game!!")
your_choice = int(input("What do you want to choose? 0 for Rock, 1 for Paper, 2 for Scissor : "))
computer_choice = random.randint(0,2) # inclusive both 0 and 2 also
print("Computer chose: " + str(computer_choice))
if your_choice == computer_choice:
    print("Match Draw...")
elif your_choice == 0 and computer_choice == 1:
    print("You Lose!")
elif your_choice == 0 and computer_choice == 2:
    print("You Win!")
elif your_choice == 1 and computer_choice == 0:
    print("You Win!")
elif your_choice == 1 and computer_choice == 2:
    print("You Lose!")
elif your_choice == 2 and computer_choice == 0:
    print("You Lose!")
elif your_choice == 2 and computer_choice == 1:
    print("You Win!")
else:
    print("You have entered invalid choice...You Lose!!")