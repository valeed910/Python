import socket

# Create socket
# Creates a TCP socket.
# AF_INET means IPv4.
# SOCK_STREAM means TCP.
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind server to IP and port,Assigns the server to IP 127.0.0.1 and port 5000.
# 127.0.0.1 means your own computer.
server.bind(("127.0.0.1", 5000))

# Listen for connection,Makes the server wait for incoming connections.
# 1 means one connection can wait in the queue.
server.listen(1)

print("Server started...")
print("Waiting for client...")

# Accept client connection Accepts a client connection.
# conn is used for communication.
# address contains the client's address.
conn, address = server.accept()

print("Client connected:", address)

while True:

    # Receive message, Receives up to 1024 bytes.
    # Converts bytes into readable text.
    message = conn.recv(1024).decode()

    if message.lower() == "exit":
        print("Client disconnected.")
        break

    print("Client:", message)

    # Send reply
    reply = input("You: ")
    # Converts the message to bytes and sends it to the client.
    conn.send(reply.encode())

    if reply.lower() == "exit":
        break

# Close connection,Closes the client connection and server socket.
conn.close()
server.close()

# The socket module is used to create a basic client-server chat application. The server creates a TCP socket using IPv4, binds it to the local IP address 127.0.0.1 and port 5000, and waits for a client connection using listen() and accept(). Once connected, the server receives messages using recv(), displays them, and sends replies using send(). The client creates its own TCP socket and connects to the server using connect(). Both programs use encode() to convert text into bytes before sending and decode() to convert received bytes back into readable text. A while loop keeps the conversation active until either side enters exit. Finally, the sockets are closed to terminate the connection.