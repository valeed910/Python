# Imports the Image class from the Pillow library for image processing.
from PIL import Image

# Get image file name
image_path = input("Enter image file name: ")

try:
    # Open image
    image = Image.open(image_path)

    # Get new dimensions
    width = int(input("Enter new width: "))
    height = int(input("Enter new height: "))

    # Resize image
    resized_image = image.resize((width, height))

    # Output file name
    output = input("Enter output image name: ")

    # Save resized image
    resized_image.save(output)

    print("\nImage resized successfully!")
    print("Saved as:", output)

except FileNotFoundError:
    print("Error: Image file not found.")
    
    # The Pillow (PIL) library is imported to perform image processing tasks. The program first asks the user to enter the name or path of an image file and opens it using the Image.open() method. It then takes the desired width and height from the user and resizes the image using the resize() method. After resizing, the program asks for an output file name and saves the new image using the save() method. Finally, it displays a success message indicating that the image has been resized successfully. A try-except block is included to handle cases where the specified image file cannot be found, ensuring the program exits gracefully with an appropriate error message.