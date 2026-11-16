import socket 
import threading
import queue

SERVER = "10.0.0.128"
PORT = 5512
ADDRESS = (SERVER, PORT)

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(ADDRESS)

connections = []

msg_queue = queue.Queue()

#Message Reciving and Broadcasting 

def handle_client(conn, addr):

    while True:
        
        msg = conn.recv(1024)

        # msg.decode("utf-8")

        msg_queue.put(msg.decode("utf-8"))
        
        if msg == b"":
            conn.close()
            
            print(f"{addr[0]} Disconnected...")

        
        else:
            print(f"{addr[0]}: {msg.decode()}")


        # if msg == b"!LIST":
        #     print("CONNECTED IPS...\n_________________")

        #     for ips in connections:
        #         print(ips)
        #     print("_________________")


def start():
    server.listen()
    
    
    while True:
        conn, addr = server.accept()

        print(f"Connected: {addr[0]}")

        connections.append(conn)
        print(f"LIST: {connections}")
        
        thread = threading.Thread(target=handle_client, args=(conn, addr))

        print(f"{addr[0]} Connected")

        thread.start()

        msg = msg_queue.get()

        #Send Message broadcast to all connected devices
        for nodes in connections:
            conn = nodes
            conn.send(msg.encode("utf-8"))

start()