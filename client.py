import socket


HOST = "127.0.0.1"
PORT = 5000


def start_client():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client.connect((HOST, PORT))
        print("Connected to Traffic Monitoring Server!")

        while True:
            vehicle_count = input(
                "\nEnter vehicle count (or q to quit): "
            )

            if vehicle_count.lower() == "q":
                break

            if not vehicle_count.isdigit():
                print("Please enter a valid non-negative number.")
                continue

            client.sendall(vehicle_count.encode())
            response = client.recv(1024).decode()
            print("Server Response:", response)

    except ConnectionRefusedError:
        print("Server is not running. Start server.py first.")

    finally:
        client.close()


if __name__ == "__main__":
    start_client()