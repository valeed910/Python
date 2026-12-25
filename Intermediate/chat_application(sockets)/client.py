# Imports Python's built-in socket library.
import socket

# Create socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to server,Assigns the server to IP 127.0.0.1 and port 5000.
# 127.0.0.1 means your own computer.
client.connect(("127.0.0.1", 5000))

print("Connected to server.")
print("Type 'exit' to close the chat.")

while True:

    # Send message
    message = input("You: ")
    # Converts the message into bytes and sends it.
    client.send(message.encode())

    if message.lower() == "exit":
        break

    # Receive reply, Receives the server's response and converts it to text.
    reply = client.recv(1024).decode()

    if reply.lower() == "exit":
        print("Server disconnected.")
        break

    print("Server:", reply)

# Close connection
client.close()