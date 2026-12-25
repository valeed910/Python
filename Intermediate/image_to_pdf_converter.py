from PIL import Image

# Number of images
n = int(input("Enter number of images: "))

images = []

# Read images
for i in range(n):
    image_path = input(f"Enter image {i + 1} file name: ")

    # Open image and convert to RGB,Converts the image to RGB mode because PDFs do not support transparency (RGBA).
    image = Image.open(image_path).convert("RGB")

    images.append(image)

# Output PDF name
output_pdf = input("Enter output PDF name: ")

# Save PDF
# Saves the first image as a PDF.
# save_all=True allows multiple pages.
# append_images=images[1:] adds the remaining images as additional PDF pages.
images[0].save(
    output_pdf,
    save_all=True,
    append_images=images[1:] 
)

print("\nImages converted to PDF successfully!")
print("Saved as:", output_pdf)
# The Pillow (PIL) library is imported to process image files and create PDF documents. The program first asks the user to enter the number of images to convert and creates an empty list to store the image objects. Using a for loop, it reads the file name of each image, opens it with the Image.open() method, and converts it to RGB mode using the convert("RGB") method because PDF files do not support transparent images. Each processed image is stored in the list using the append() method. After all images have been loaded, the user enters the name of the output PDF file. The save() method is then used to create the PDF, where the first image becomes the first page and the remaining images are added as additional pages using the append_images parameter. Finally, the program displays a success message along with the name of the generated PDF file.