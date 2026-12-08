import socket
import sympy
import multiprocessing
from sympy import symbols, simplify

HOST = "127.0.0.1"
PORT = 5000

# SymPy: represent vehicle count mathematically
vehicles = symbols("vehicles")
traffic_formula = simplify(vehicles)

# Functional programming: pure classification function
def classify_traffic(vehicle_count):
    if vehicle_count < 10:
        return "LOW"
    elif vehicle_count < 25:
        return "MODERATE"
    else:
        return "HEAVY"

# FSM: define traffic states and transitions
def traffic_state(vehicle_count):
    state = classify_traffic(vehicle_count)

    transitions = {
        "LOW": "Low Traffic",
        "MODERATE": "Moderate Traffic",
        "HEAVY": "Heavy Traffic"
    }

    return transitions[state]
def process_traffic(vehicle_count):
    return classify_traffic(vehicle_count)


def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(1)

    print("Traffic Monitoring Server Started")
    print("Waiting for client connection...")

    try:
        connection, address = server.accept()
        with connection:
            print("Client connected:", address)

            while True:
                data = connection.recv(1024)
                if not data:
                    break

                try:
                    vehicle_count = int(data.decode().strip())
                    with multiprocessing.Pool(1) as pool:
                             traffic_status = pool.apply(traffic_state, (vehicle_count,))
                    response = f"Vehicles: {vehicle_count} | Status: {traffic_status}"
                except ValueError:
                    response = "Please send a valid vehicle count."

                connection.sendall(response.encode())
                print(response)

    finally:
        server.close()


if __name__ == "__main__":
    start_server()