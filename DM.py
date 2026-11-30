import socket
import datetime
import queue
import threading
from Client import message

ip_address = queue.Queue()

def test():
    global server

    SERVER = "0.0.0.0"
    PORT = 2009
    
    ADDRESS = (SERVER, PORT)

    print("TEST")

    msg_queue = queue.Queue()

    timestamp = queue.Queue()

    store_ip = queue.Queue()

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
   

    server.bind(ADDRESS)

    server.listen()

    conn, addr = server.accept()
    ip_address.put(addr)

    print(f"Connected by {addr[0]} on port {addr[1]}")
    threading.Thread(target=receive, args=(conn), daemon=True).start()

    while True:
        conn.sendall(message.encode("utf-8"))



        
def receive(conn):
    while True:
        data = conn.recv(1024)
        print(f"{ip_address[0]}: {data.decode("utf-8")}")


if __name__ == "__main__":
    test()