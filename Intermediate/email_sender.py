# Imports Python's SMTP library for communicating with mail servers.
import smtplib
# Provides a convenient way to create an email message.
from email.message import EmailMessage

# Sender details
sender_email = input("Enter your email: ")
app_password = input("Enter your app password: ")

# Receiver details
receiver_email = input("Enter receiver email: ")
subject = input("Enter email subject: ")
message = input("Enter email message: ")

try:
    # Create email
    email = EmailMessage()

    email["From"] = sender_email
    email["To"] = receiver_email
    email["Subject"] = subject

    email.set_content(message)

    # Connect to Gmail SMTP server,Connects securely to Gmail's SMTP server.
# Port 465 is used for SSL.
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:

        # Login to Gmail
        server.login(sender_email, app_password)

        # Send email
        server.send_message(email)

    print("\nEmail sent successfully!")

except Exception as e:
    print("Error:", e)
    
    # The smtplib and EmailMessage modules are used to create an email-sending application in Python. The program first collects the sender's email, Gmail App Password, receiver's email, subject, and message from the user. An EmailMessage object is then created and configured with the sender, receiver, subject, and message content. The program connects securely to Gmail's SMTP server using SMTP_SSL() on port 465, authenticates the sender using a Gmail App Password, and sends the email using send_message(). A try-except block handles any errors that occur during the connection, authentication, or sending process.