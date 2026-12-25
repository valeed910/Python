# Used to save and load contacts from a JSON file.
import json
# Used to check whether the contacts file already exists.
import os

FILE_NAME = "contacts.json"


# Load Contacts
def load_contacts():
    if os.path.exists(FILE_NAME):
        # Opens the file in Read Mode.
        with open(FILE_NAME, "r") as file:
            # Converts JSON into a Python dictionary.
            return json.load(file)
    return {}


# Save Contacts
def save_contacts():
    # Open file in Write Mode.
    with open(FILE_NAME, "w") as file:
        # Converts Python dictionary into JSON.
        json.dump(contacts, file, indent=4)


# Add Contact
def add_contact():
    name = input("Enter Name: ").strip()

    if name in contacts:
        print("Contact already exists!")
        return

    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")

    contacts[name] = {
        "Phone": phone,
        "Email": email
    }

    save_contacts()
    print("Contact Added Successfully!")


# View Contacts
def view_contacts():
    if not contacts:
        print("No contacts found.")
        return

    print("\n----- Contact List -----")
    # Loops over every contact.
    for name, details in contacts.items():
        print(f"\nName : {name}")
        print(f"Phone: {details['Phone']}")
        print(f"Email: {details['Email']}")


# Search Contact
def search_contact():
    name = input("Enter Name to Search: ").strip()

    if name in contacts:
        print("\nContact Found")
        print("Name :", name)
        print("Phone:", contacts[name]["Phone"])
        print("Email:", contacts[name]["Email"])
    else:
        print("Contact not found.")


# Update Contact
def update_contact():
    name = input("Enter Contact Name: ").strip()

    if name not in contacts:
        print("Contact not found.")
        return

    phone = input("Enter New Phone: ")
    email = input("Enter New Email: ")

    contacts[name]["Phone"] = phone
    contacts[name]["Email"] = email

    save_contacts()
    print("Contact Updated Successfully!")


# Delete Contact
def delete_contact():
    name = input("Enter Contact Name: ").strip()

    if name in contacts:
        del contacts[name]
        save_contacts()
        print("Contact Deleted Successfully!")
    else:
        print("Contact not found.")


# Main Program
contacts = load_contacts()

while True:
    print("\n========== CONTACT BOOK ==========")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_contact()

    elif choice == "2":
        view_contacts()

    elif choice == "3":
        search_contact()

    elif choice == "4":
        update_contact()

    elif choice == "5":
        delete_contact()

    elif choice == "6":
        print("Thank you for using Contact Book!")
        break

    else:
        print("Invalid Choice! Please try again.")