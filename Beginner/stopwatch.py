import time

input("Press Enter to start the stopwatch...")

# Stores the current time (start time).
start_time = time.time()

input("Press Enter to stop the stopwatch...")

# Stores the current time (end time).
end_time = time.time()

# Calculates the total time taken.
elapsed_time = end_time - start_time

# Displays the elapsed time rounded to 2 decimal places.
print("Elapsed Time:", round(elapsed_time, 2), "seconds")