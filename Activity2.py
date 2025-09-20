import random
options = ["Rock", "paper", "Scissors"]
user_choice = input("Choose Rock, paper, or Scissors:")
computer_choice = random.choice(options)
print("You chose:", user_choice)
print("computer chose:", user_choice)
if user_choice == computer_choice:
    print("It's a tie")
elif user_choice == "Rock" and computer_choice == "Scissors":
    print("Rock smashes Scissors! You win")
elif user_choice == "Paper" and computer_choice == "Rock":
    print("Paper covers rock")
elif user_choice == "Scissors" and computer_choice == "Paper":
    print("Rock smashes Scissors! You win")
else:
    print("You loose")