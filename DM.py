import socket
import datetime
import queue
import threading
from datetime import datetime
import time
import os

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
        try:
            msg = input("\nENTER DM MESSAGE: ")
            conn.sendall(msg.encode("utf-8"))
            print(f"\nYOU | {datetime.now().strftime("%Y-%m-%d %I:%M:%S %p")} : {msg}")

            if msg == "!CLOSE" or msg == b"":
                
                os._exit(0)
                break
        except KeyboardInterrupt:
            os._exit(0)


def receive(conn, peer_addr):
    while data := conn.recv(1024):
        timestamp = datetime.now().strftime("%Y-%m-%d %I:%M:%S %p")


        print(peer_addr)
        print(f"\n{peer_addr} | {timestamp}: {data.decode("utf-8")}")


if __name__ == "__main__":
    test()