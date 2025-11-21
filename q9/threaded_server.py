import socket
import threading

def handle_client(client_socket, client_address):
    print(f"[NEW CONNECTION] {client_address} connected")

    try:
        while True:
            message = client_socket.recv(1024).decode('utf-8')
            if not message or message.lower == 'exit':
                break

            print(f"[{client_address} Received: {message}]")

            response = message.upper()
            client_socket.send(response.encode('utf-8'))
    except Exception as e:
        print(f"[ERROR] {e}")
    finally:
        print(f"[CONNECTION CLOSED] {client_address}")
        client_socket.close()

def main():
    host = '127.0.0.1'
    port = 9999

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((host, port))
    server.listen(5)
    print(f"[*] Server listening on {host}:{port}")

    while True:
        client_socket, addr = server.accept()
        thread = threading.Thread(target=handle_client, args=(client_socket, addr))
        thread.start()

if __name__ == "__main__":
    main()
