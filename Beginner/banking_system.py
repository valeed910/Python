balance = 0

while True:
    print("\n===== BANKING SYSTEM =====")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("Current Balance: ₹", balance)

    elif choice == "2":
        amount = float(input("Enter deposit amount: ₹"))
        balance += amount
        print("₹", amount, "deposited successfully!")

    elif choice == "3":
        amount = float(input("Enter withdrawal amount: ₹"))
        if amount <= balance:
            balance -= amount
            print("₹", amount, "withdrawn successfully!")
        else:
            print("Insufficient balance!")

    elif choice == "4":
        print("Thank you for using our Banking System!")
        break

    else:
        print("Invalid choice! Please try again.")