import socket
import datetime
import queue
import threading
from datetime import datetime
import time

welcome = "HELLO!"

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

    # threading.Thread(target=join_self, daemon=True).start()

    conn, addr = server.accept()
    conn.send(welcome.encode("utf-8"))

    print(f"Connected by {addr[0]} on port {addr[1]}")
    threading.Thread(target=receive, args=(conn, addr[0]), daemon=True).start()

    while True:
        msg = input("DM ENTER: ")
        conn.sendall(msg.encode("utf-8"))


def receive(conn, peer_addr):
    while data := conn.recv(1024):
        timestamp = datetime.now().strftime("%Y-%m-%d %I:%M:%S %p")


        print(peer_addr)
        print(f"{peer_addr} | {timestamp}: {data.decode("utf-8")}")

# def join_self(): 
    
#     client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
#     client.connect(("10.0.0.128", 2009))
#     print("CONNECTED TO DM SERVER")

#     threading.Thread(target=receive, args=(client, "server"), daemon=True).start()

#     while True:
       
#         client.sendall(input().encode("utf-8"))
if __name__ == "__main__":
    test()