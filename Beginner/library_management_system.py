books = []

while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        book = input("Enter book name: ")
        books.append(book)
        print("Book added successfully!")

    elif choice == "2":
        if len(books) == 0:
            print("No books available.")
        else:
            print("\nAvailable Books:")
            for i, book in enumerate(books, start=1):
                print(i, ".", book)

    elif choice == "3":
        if len(books) == 0:
            print("No books available to borrow.")
        else:
            print("\nAvailable Books:")
            for i, book in enumerate(books, start=1):
                print(i, ".", book)

            book = input("Enter book name to borrow: ")

            if book in books:
                books.remove(book)
                print(book, "borrowed successfully!")
            else:
                print("Book not found.")

    elif choice == "4":
        book = input("Enter book name to return: ")
        books.append(book)
        print(book, "returned successfully!")

    elif choice == "5":
        print("Thank you for using the Library Management System!")
        break

    else:
        print("Invalid choice! Please try again.")