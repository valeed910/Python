import csv

# Ask user for CSV file name
file_name = input("Enter CSV file name: ")

try:
    # Open CSV file
    with open(file_name, "r", newline="") as file:
        reader = csv.reader(file)

        # Read all rows
        data = list(reader)

    # Check if file is empty
    if len(data) == 0:
        print("CSV file is empty.")
        exit()

    # Get column names
    headers = data[0]

    # Data rows
    rows = data[1:]

    # Count rows and columns
    row_count = len(rows)
    column_count = len(headers)

    # Count missing values
    missing_values = 0
    for row in rows:
        for value in row:
            if value.strip() == "":
                missing_values += 1

    print("\n------ CSV File Analysis ------")
    print("Rows           :", row_count)
    print("Columns        :", column_count)
    print("Column Names   :", headers)
    print("Missing Values :", missing_values)

    # Average of numeric columns
    print("\nAverage of Numeric Columns:")

    for col in range(column_count):
        total = 0
        count = 0

        for row in rows:
            try:
                number = float(row[col])
                total += number
                count += 1
            except:
                pass

        if count > 0:
            print(headers[col], ":", round(total / count, 2))

except FileNotFoundError:
    print("Error: File not found.")