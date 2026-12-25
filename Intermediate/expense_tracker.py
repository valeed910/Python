# Imports Python's built-in SQLite module to interface with lightweight, file-based databases.
import sqlite3
# Imports date tools to parse and format dates automatically.
from datetime import datetime

# ==========================================
# DATABASE CONNECTION & TABLE SETUP
# ==========================================
def create_connection():
    """Connect to the SQLite database file expenses.db."""
    try:
        # Opens (or creates if absent) a local database file named expenses.db.
        conn = sqlite3.connect("expenses.db")
        return conn
    except sqlite3.Error as e:
        print(f"[ERROR] Could not connect to database: {e}")
        return None

def create_table():
    """Create the expenses table if it does not already exist."""
    conn = create_connection()
    if conn is not None:
        try:
            # Creates a cursor object, which acts as a control handle to execute SQL commands and retrieve query results.
            cursor = conn.cursor()
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS expenses (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    date TEXT NOT NULL,
                    category TEXT NOT NULL,
                    description TEXT,
                    amount REAL NOT NULL
                )
            """
            )
            conn.commit()
        except sqlite3.Error as e:
            print(f"[ERROR] Failed to create table: {e}")
        finally:
            conn.close()


# ==========================================
# INPUT VALIDATION HELPER FUNCTIONS
# ==========================================
def get_valid_amount(prompt):
    """Ensure the user enters a positive decimal number for amount."""
    while True:
        try:
            amount = float(input(prompt).strip())
            if amount <= 0:
                print("Amount must be greater than 0. Please try again.")
                continue
            return amount
        except ValueError:
            print("Invalid input! Please enter a valid number (e.g., 15.50).")


def get_valid_date(prompt):
    """Ensure date is in YYYY-MM-DD format or default to today's date."""
    while True:
        date_str = input(prompt).strip()
        if not date_str:
            return datetime.today().strftime("%Y-%m-%d")
        try:
            datetime.strptime(date_str, "%Y-%m-%d")
            return date_str
        except ValueError:
            print(
                "Invalid date format! Please use YYYY-MM-DD (e.g., 2026-08-14)."
            )


def get_valid_int(prompt):
    """Ensure the user enters a valid positive integer ID."""
    while True:
        try:
            val = int(input(prompt).strip())
            if val <= 0:
                print("ID must be a positive integer.")
                continue
            return val
        except ValueError:
            print("Invalid input! Please enter a valid integer.")


# ==========================================
# CRUD OPERATIONS & MENU FUNCTIONS
# ==========================================
def add_expense():
    """1. Add a new expense record."""
    print("\n--- Add New Expense ---")
    date = get_valid_date(
        "Enter date (YYYY-MM-DD) [Press Enter for today's date]: "
    )
    category = (
        input("Enter category (e.g., Food, Transport, Bills): ").strip().title()
    )
    if not category:
        category = "General"
    description = input("Enter description (optional): ").strip()
    amount = get_valid_amount("Enter amount ($): ")

    conn = create_connection()
    if conn:
        try:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO expenses (date, category, description, amount)
                VALUES (?, ?, ?, ?)
            """,
                (date, category, description, amount),
            )
            conn.commit()
            print(
                f"[SUCCESS] Expense of ${amount:.2f} added under category '{category}'."
            )
        except sqlite3.Error as e:
            print(f"[ERROR] Failed to add expense: {e}")
        finally:
            conn.close()


def view_all_expenses():
    """2. View all recorded expenses."""
    print("\n--- All Expenses ---")
    conn = create_connection()
    if conn:
        try:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT id, date, category, description, amount FROM expenses ORDER BY date DESC"
            )
            records = cursor.fetchall()

            if not records:
                print("No expenses recorded yet.")
                return

            print("-" * 75)
            print(
                f"{'ID':<5} | {'Date':<12} | {'Category':<15} | {'Description':<22} | {'Amount ($)':<10}"
            )
            print("-" * 75)
            for row in records:
                desc = row[3] if row[3] else "N/A"
                if len(desc) > 20:
                    desc = desc[:17] + "..."
                print(
                    f"{row[0]:<5} | {row[1]:<12} | {row[2]:<15} | {desc:<22} | {row[4]:<10.2f}"
                )
            print("-" * 75)
        except sqlite3.Error as e:
            print(f"[ERROR] Failed to fetch expenses: {e}")
        finally:
            conn.close()


def search_by_category():
    """3. Search expenses matching a specific category."""
    print("\n--- Search Expenses by Category ---")
    category = input("Enter category to search: ").strip()
    if not category:
        print("Category search term cannot be empty.")
        return

    conn = create_connection()
    if conn:
        try:
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT id, date, category, description, amount 
                FROM expenses 
                WHERE LOWER(category) = LOWER(?) 
                ORDER BY date DESC
            """,
                (category,),
            )
            records = cursor.fetchall()

            if not records:
                print(f"No expenses found under category '{category}'.")
                return

            print("-" * 75)
            print(
                f"{'ID':<5} | {'Date':<12} | {'Category':<15} | {'Description':<22} | {'Amount ($)':<10}"
            )
            print("-" * 75)
            total = 0.0
            for row in records:
                desc = row[3] if row[3] else "N/A"
                if len(desc) > 20:
                    desc = desc[:17] + "..."
                print(
                    f"{row[0]:<5} | {row[1]:<12} | {row[2]:<15} | {desc:<22} | {row[4]:<10.2f}"
                )
                total += row[4]
            print("-" * 75)
            print(f"Total spent in '{category}': ${total:.2f}")
        except sqlite3.Error as e:
            print(f"[ERROR] Failed to search expenses: {e}")
        finally:
            conn.close()


def calculate_total():
    """4. Calculate overall summary statistics."""
    print("\n--- Total Expenses Summary ---")
    conn = create_connection()
    if conn:
        try:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT SUM(amount), COUNT(id), AVG(amount) FROM expenses"
            )
            result = cursor.fetchone()

            total_sum = result[0] if result[0] is not None else 0.0
            count = result[1]
            avg_amount = result[2] if result[2] is not None else 0.0

            print(f"Total Entries:    {count}")
            print(f"Average Expense:  ${avg_amount:.2f}")
            print(f"Total Spent:      ${total_sum:.2f}")
        except sqlite3.Error as e:
            print(f"[ERROR] Failed to calculate total: {e}")
        finally:
            conn.close()


def update_expense():
    """5. Update an existing expense record."""
    print("\n--- Update Expense ---")
    view_all_expenses()
    expense_id = get_valid_int("Enter the ID of the expense to update: ")

    conn = create_connection()
    if conn:
        try:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT * FROM expenses WHERE id = ?", (expense_id,)
            )
            record = cursor.fetchone()

            if not record:
                print(f"No expense found with ID {expense_id}.")
                return

            print(
                f"\nCurrent Values -> Date: {record[1]} | Category: {record[2]} | Desc: {record[3]} | Amount: ${record[4]:.2f}"
            )
            print("Enter new values (or press Enter to keep current value):\n")

            new_date = input(f"New Date (YYYY-MM-DD) [{record[1]}]: ").strip()
            if new_date:
                try:
                    datetime.strptime(new_date, "%Y-%m-%d")
                except ValueError:
                    print("Invalid date format. Update cancelled.")
                    return
            else:
                new_date = record[1]

            new_category = (
                input(f"New Category [{record[2]}]: ").strip().title()
            )
            if not new_category:
                new_category = record[2]

            new_description = input(f"New Description [{record[3]}]: ").strip()
            if not new_description:
                new_description = record[3]

            new_amount_str = input(f"New Amount [{record[4]}]: ").strip()
            if new_amount_str:
                try:
                    new_amount = float(new_amount_str)
                    if new_amount <= 0:
                        print("Amount must be greater than 0. Update cancelled.")
                        return
                except ValueError:
                    print("Invalid amount. Update cancelled.")
                    return
            else:
                new_amount = record[4]

            cursor.execute(
                """
                UPDATE expenses 
                SET date = ?, category = ?, description = ?, amount = ? 
                WHERE id = ?
            """,
                (
                    new_date,
                    new_category,
                    new_description,
                    new_amount,
                    expense_id,
                ),
            )
            conn.commit()
            print(f"[SUCCESS] Expense ID {expense_id} updated successfully.")
        except sqlite3.Error as e:
            print(f"[ERROR] Failed to update expense: {e}")
        finally:
            conn.close()


def delete_expense():
    """6. Delete an expense record by ID."""
    print("\n--- Delete Expense ---")
    view_all_expenses()
    expense_id = get_valid_int("Enter the ID of the expense to delete: ")

    conn = create_connection()
    if conn:
        try:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT * FROM expenses WHERE id = ?", (expense_id,)
            )
            record = cursor.fetchone()

            if not record:
                print(f"No expense found with ID {expense_id}.")
                return

            confirm = (
                input(
                    f"Are you sure you want to delete ID {expense_id} (${record[4]:.2f} - {record[2]})? (y/n): "
                )
                .strip()
                .lower()
            )
            if confirm == "y":
                cursor.execute(
                    "DELETE FROM expenses WHERE id = ?", (expense_id,)
                )
                conn.commit()
                print(
                    f"[SUCCESS] Expense ID {expense_id} deleted successfully."
                )
            else:
                print("Deletion cancelled.")
        except sqlite3.Error as e:
            print(f"[ERROR] Failed to delete expense: {e}")
        finally:
            conn.close()


# ==========================================
# MAIN APPLICATION LOOP
# ==========================================
def main():
    create_table()

    while True:
        print("\n" + "=" * 35)
        print("      EXPENSE TRACKER MENU       ")
        print("=" * 35)
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Search Expenses by Category")
        print("4. Calculate Total Expenses")
        print("5. Update Expense")
        print("6. Delete Expense")
        print("7. Exit")
        print("=" * 35)

        choice = input("Enter choice (1-7): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_all_expenses()
        elif choice == "3":
            search_by_category()
        elif choice == "4":
            calculate_total()
        elif choice == "5":
            update_expense()
        elif choice == "6":
            delete_expense()
        elif choice == "7":
            print("\nThank you for using Expense Tracker. Goodbye!")
            break
        else:
            print("Invalid choice! Please select a number from 1 to 7.")


if __name__ == "__main__":
    main()