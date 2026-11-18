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

store_ip = queue.Queue()

def handle_client(conn, addr):

    while True:
        
        msg = conn.recv(1024)

        msg_queue.put(msg.decode("utf-8"))

        store_ip.put(addr[0])

        
        if msg == b"!CLOSE" or not msg:
            conn.close()
            
            print(f"{addr[0]} Disconnected...")
            
        else:
            print(f"{addr[0]}: {msg.decode()}")


        # if msg == b"!LIST":
        #     print("CONNECTED IPS...\n_________________")

        #     for ips in connections:
        #         print(ips)
        #     print("_________________")


def broadcast():
    while True:
        store_ip_send = store_ip.get()
        msg = f"{store_ip_send}: {msg_queue.get()}"


        for nodes in connections:
            conn = nodes
            conn.send(msg.encode("utf-8"))

def start():
    server.listen()
    
    
    while True:
        conn, addr = server.accept()

        print(f"Connected: {addr[0]}")

        connections.append(conn)
        print(f"LIST: {connections}")
        
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        boradcast_thread = threading.Thread(target=broadcast, daemon=True).start()

        print(f"{addr[0]} Connected")

        thread.start()


start()