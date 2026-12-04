import socket

# Create UDP socket
server_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

server_socket.bind(("127.0.0.1", 12345))

# Store connected clients
clients = {}

print("================================")
print("       UDP CHAT SERVER")
print("================================")
print("Server is running...")
print("Waiting for clients...\n")

while True:
    data, client_address = server_socket.recvfrom(1024)

    message = data.decode()
    parts = message.split("|", 2)

    command = parts[0]

    # Client joins
    if command == "JOIN":
        name = parts[1]
        clients[client_address] = name

        print(f"[JOINED] {name} connected")

    # Client sends a message
    elif command == "MSG":
        name = parts[1]
        chat_message = parts[2]

        print(f"[MESSAGE] {name}: {chat_message}")

        # Forward message to other clients
        for address, client_name in clients.items():
            if address != client_address:
                response = f"CHAT|{name}|{chat_message}"
                server_socket.sendto(
                    response.encode(),
                    address
                )

    # Client leaves
    elif command == "QUIT":
        name = clients.pop(client_address, "Unknown")
        print(f"[LEFT] {name} disconnected")