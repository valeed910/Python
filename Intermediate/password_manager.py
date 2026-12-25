# Imports the json module to store data in JSON format.
import json
import os

FILE_NAME = "passwords.json"

# Load passwords
def load_passwords():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return {}

# Save passwords
def save_passwords(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

# Main Program
passwords = load_passwords()

while True:

    print("\n===== Password Manager =====")
    print("1. Add Password")
    print("2. View Passwords")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        website = input("Website: ")
        username = input("Username: ")
        password = input("Password: ")

        passwords[website] = {
            "Username": username,
            "Password": password
        }

        save_passwords(passwords)
        print("Password Saved Successfully!")

    elif choice == "2":

        if len(passwords) == 0:
            print("No passwords saved.")

        else:
            print("\nSaved Passwords:\n")

            for website, details in passwords.items():
                print("Website :", website)
                print("Username:", details["Username"])
                print("Password:", details["Password"])
                print("-" * 30)

    elif choice == "3":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")