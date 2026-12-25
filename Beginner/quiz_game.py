score = 0

print("===== Python Quiz Game =====")

answer = input("1. What is the capital of India? ")
if answer.lower() == "new delhi":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

answer = input("2. Which language is used for AI and ML? ")
if answer.lower() == "python":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

answer = input("3. What is 5 + 7? ")
if answer == "12":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

print("\nYour Final Score:", score, "/3")