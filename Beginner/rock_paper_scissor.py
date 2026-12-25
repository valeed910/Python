import random

choices = ["rock", "paper", "scissors"]
# random.choice(list) → Picks a random item from a list.
computer = random.choice(choices)
# .lower() → Converts a string to lowercase.
user = input("Enter rock, paper, or scissors: ").lower()

print("Computer chose:", computer)

if user == computer:
    print("It's a tie!")
#or → True if at least one condition is true.
# and → True only if both conditions are true.
elif (user == "rock" and computer == "scissors") or \
     (user == "paper" and computer == "rock") or \
     (user == "scissors" and computer == "paper"):
    print("🎉 You win!")

elif user in choices:    # in → Checks whether a value exists in a list.
   print("😢 Computer wins!")

else:
    print("Invalid input!")