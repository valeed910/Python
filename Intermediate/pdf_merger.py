# Imports the PdfMerger class from the PyPDF2 library.
from PyPDF2 import PdfMerger

# Create merger object
merger = PdfMerger()

# Number of PDF files
n = int(input("Enter number of PDF files: "))

# Add PDF files
for i in range(n):
    pdf = input(f"Enter PDF file {i + 1}: ")
    merger.append(pdf)

# Output file name
output = input("Enter output PDF name: ")

# Save merged PDF
merger.write(output)
merger.close()

print("\nPDFs merged successfully!")
print("Saved as:", output)

# The PyPDF2 library is imported to merge multiple PDF files into a single document. A PdfMerger object is created to manage the merging process. The program first asks the user for the number of PDF files to merge, then uses a for loop to read the name or path of each PDF file and adds it to the merger using the append() method. After all files are added, the user enters the name of the output PDF. The write() method creates the merged PDF, while the close() method releases the resources used by the merger object. Finally, the program displays a success message along with the name of the generated PDF.