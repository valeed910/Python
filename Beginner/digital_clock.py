from datetime import datetime
# Imports the time module to pause the program.
import time

# Creates an infinite loop so the clock keeps running.
while True:
    
    # Gets the current time and formats it as Hours:Minutes:Seconds.
    current_time = datetime.now().strftime("%H:%M:%S")
    
    # end="\r" moves the cursor back to the beginning instead of printing a new line
    print(current_time, end="\r")
    
    # Waits for 1 second before updating the time again.
    time.sleep(1)