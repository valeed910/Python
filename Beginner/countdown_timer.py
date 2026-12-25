import time

seconds = int(input("Enter time in seconds: "))

while seconds > 0:
    print("Time Left:", seconds, "seconds")
    time.sleep(1)
    
    # Decreases the timer by 1 second after each loop.
    seconds -= 1

print("Time's Up!")