
# imports datetime module 
# Imports the datetime class.
from datetime import datetime
# Get birth year from the user
birth_year = int(input("Enter your birth year: "))

# Get the current year
# datetime.now() → Returns the current date and time.
# .year → Returns only the year from the current date.
current_year = datetime.now().year

# Calculate age
age = current_year - birth_year

# Display the result
print("Your age is:", age, "years")