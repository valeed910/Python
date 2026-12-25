# Imports the os module to work with files and folders.
import os
# Imports shutil to move files.
import shutil

# Folder categories
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".pptx", ".xlsx"],
    "Music": [".mp3", ".wav", ".aac"],
    "Archives": [".zip", ".rar", ".7z"],
    "Programs": [".exe", ".msi", ".py", ".cpp", ".java"],
}

# Ask user for folder path
folder_path = input("Enter folder path: ")

# Check if folder exists
if not os.path.exists(folder_path):
    print("Folder does not exist!")
    exit()

# Loop through all files , Loops through every file and folder inside the given directory.
for file in os.listdir(folder_path):
    file_path = os.path.join(folder_path, file)

    # Ignore folders
    if os.path.isdir(file_path):
        continue

    # Get file extension, Separates the filename and its extension.
    _, extension = os.path.splitext(file)

    moved = False

    # Check category
    for folder_name, extensions in file_types.items():
        if extension.lower() in extensions:

            destination_folder = os.path.join(folder_path, folder_name)

            # Create folder if not present
            os.makedirs(destination_folder, exist_ok=True)

            # Move file
            shutil.move(file_path, os.path.join(destination_folder, file))

            print(f"Moved: {file} -> {folder_name}")

            moved = True
            break

    # Unknown files
    if not moved:
        other_folder = os.path.join(folder_path, "Others")
        os.makedirs(other_folder, exist_ok=True)
        shutil.move(file_path, os.path.join(other_folder, file))
        print(f"Moved: {file} -> Others")

print("\nFile organization completed!")