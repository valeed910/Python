import random

# Imports the string module, which provides predefined sets of characters.
import string

# Combine letters, digits, and special characters
characters = string.ascii_letters + string.digits + string.punctuation

# Get password length from the user
length = int(input("Enter password length: "))

# Creates an empty string to store the generated password.
password = ""

# Runs the loop length times.
# random.choice(characters) picks one random character each time.
# += appends the character to the password.
for i in range(length):
    password += random.choice(characters)

# Display the password
print("Generated Password:", password)