import os

# Get folder path
folder_path = input("Enter folder path: ")

# Get file prefix
prefix = input("Enter new file prefix: ")

try:
    # Get all files
    files = os.listdir(folder_path)

    count = 1

    for file in files:

        old_path = os.path.join(folder_path, file)

        # Skip folders
        if os.path.isdir(old_path):
            continue

        # Get file extension
        name, extension = os.path.splitext(file)

        # Create new name
        new_name = f"{prefix}{count}{extension}"

        new_path = os.path.join(folder_path, new_name)

        # Rename file
        os.rename(old_path, new_path)

        print(f"{file} → {new_name}")

        count += 1

    print("\nFiles renamed successfully!")

except FileNotFoundError:
    print("Folder not found!")