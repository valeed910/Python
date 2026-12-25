# Creates an empty list to store tasks.
tasks = []

# Runs the program continuously until the user chooses to exit.
while True:
    print("\n===== TO-DO LIST =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")

# Takes the user's menu choice.
    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter a new task: ")
        # Adds a new task to the list.
        tasks.append(task)
        print("Task added successfully!")

    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks available.")
        else:
            print("\nYour Tasks:")
            for i, task in enumerate(tasks, start=1):
                print(i, ".", task)

    elif choice == "3":
        if len(tasks) == 0:
            print("No tasks to remove.")
        else:
            # Displays each task with a number starting from 1.
            for i, task in enumerate(tasks, start=1): # enumerate-> Loops through a list while providing an index.
                print(i, ".", task)

            remove = int(input("Enter task number to remove: "))
            if 1 <= remove <= len(tasks):
                removed_task = tasks.pop(remove - 1) #Removes the selected task from the list.
                print(removed_task, "removed successfully!")
            else:
                print("Invalid task number.")

    elif choice == "4":
        print("Goodbye!")
        # Stops the loop and exits the program.
        break

    else:
        print("Invalid choice. Try again.")