import socket
import threading

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server_address = ("127.0.0.1", 12345)

name = "Alice"

client.sendto(
    ("JOIN|" + name).encode(),
    server_address
)

print("Connected as Alice")
print("Type exit to leave\n")

def receive_messages():
    while True:
        try:
            data, address = client.recvfrom(1024)
            print("\n" + data.decode())
            print("Enter message: ", end="", flush=True)
        except OSError:
            break

thread = threading.Thread(
    target=receive_messages,
    daemon=True
)
thread.start()

try:
    while True:
        msg = input("Enter message: ")

        if msg.lower() == "exit":
            client.sendto(b"QUIT", server_address)
            break

        if msg.strip():
            message = "MSG|" + name + "|" + msg
            client.sendto(message.encode(), server_address)

except KeyboardInterrupt:
    client.sendto(b"QUIT", server_address)

finally:
    client.close()
    print("Alice disconnected")