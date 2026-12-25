# Imports PdfReader to read PDF files and PdfWriter to create new PDF files.
from PyPDF2 import PdfReader, PdfWriter

# Get PDF file name
pdf_file = input("Enter PDF file name: ")

try:
    # Open PDF
    reader = PdfReader(pdf_file)

    # Total pages
    total_pages = len(reader.pages)

    print("Total Pages:", total_pages)

    # Split each page
    for i in range(total_pages):
        # Creates a new PDF writer object for the current page.
        writer = PdfWriter()

        # Add one page, Adds the current page to the new PDF.
        writer.add_page(reader.pages[i])

        # Output file name
        output_file = f"Page_{i + 1}.pdf"

        # Save page,Opens a new PDF file in binary write mode
        with open(output_file, "wb") as output:
            # Writes the current page into the new PDF file.
            writer.write(output)

        print(f"Created: {output_file}")

    print("\nPDF split successfully!")

except FileNotFoundError:
    print("Error: PDF file not found.")
    # The PyPDF2 library is imported to read and create PDF files. The program first asks the user to enter the name of the PDF file and opens it using the PdfReader class. It then counts the total number of pages and displays the count. Using a for loop, the program processes each page one by one by creating a new PdfWriter object, adding the current page, and saving it as a separate PDF file with a unique name such as Page_1.pdf, Page_2.pdf, and so on. After all pages have been extracted and saved, the program displays a success message. A try-except block is used to handle the situation where the specified PDF file does not exist, ensuring the program terminates gracefully with an appropriate error message