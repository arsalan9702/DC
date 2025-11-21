import socket

host = '127.0.0.1'
port  =9999

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((host, port))

print(f"Connected to server at {host}:{port}. Type 'exit' to quit.")

while True:
    message = input(">")
    if message.lower() == 'exit':
        client.send(message.encode('utf-8'))
        break

    client.send(message.encode('utf-8'))
    response = client.recv(1024).decode('utf-8')
    print(f"Server response: {response}")

client.close()