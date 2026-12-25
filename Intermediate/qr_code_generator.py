import qrcode

# Take input from user
data = input("Enter text or URL: ")

# Create QR Code
qr = qrcode.make(data)

# Save QR Code as image
qr.save("qrcode.png")

print("QR Code generated successfully!")
print("Saved as: qrcode.png")