import socket 
import threading

SERVER = "10.0.0.128"
PORT = 5512
ADDRESS = (SERVER, PORT)

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(ADDRESS)

data = 'hello!'

connections = []


def handle_client(conn, addr):

    while True:
        
        msg = conn.recv(1024)
        
        if msg == b"":
            conn.close()
            
            return print(f"{addr[0]} Disconnected...")
        else:
            print(f"{addr[0]}: {msg.decode()}")

        if msg == b"!LIST":
            print("CONNECTED IPS...\n_________________")

            for ips in connections:
                print(ips)
            print("_________________")
                



def start():
    server.listen()
    
    while True:
        conn, addr = server.accept()

        print(f"Connected: {addr[0]}")

        conn.send(data.encode("utf-8"))

        
        connections.append(addr[0])


        thread = threading.Thread(target=handle_client, args=(conn, addr))

        print(f"{addr[0]} Connected")

        thread.start()

start()