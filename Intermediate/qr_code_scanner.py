# Imports the OpenCV library for image processing.
import cv2
# imports decode module form pyzbar library
from pyzbar.pyzbar import decode

# Get image path from user
image_path = input("Enter QR code image path: ")

# Read image
image = cv2.imread(image_path)

# Check if image exists
if image is None:
    print("Image not found!")
else:
    # Decode QR Code
    qr_codes = decode(image)

    if len(qr_codes) == 0:
        print("No QR Code found!")
    else:
        print("\n------ QR Code Data ------")

        for qr in qr_codes:
            data = qr.data.decode("utf-8")
            print("Data :", data)