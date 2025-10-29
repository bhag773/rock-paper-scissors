import random
choices = ["scissors","paper","rock"]

player_choice = input("choose rock, paper or scissors: ").lower()
computer = random.choice(choices)
print(f"Computer choose {computer}")

if (player_choice == computer):
    print("Tie")

elif (player_choice == "rock" and computer == "scissors") or (player_choice == "paper" and computer == "rock") or(player_choice == "scissors" and computer == "paper"):
    print("You Win")


else:
    print("You Lose")
