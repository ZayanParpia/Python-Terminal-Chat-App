import socket
import datetime
import queue
import threading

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

    print(f"Connected by {addr[0]} on port {addr[1]}")
    threading.Thread(target=receive, args=(conn,), daemon=True).start()

    while True:
        msg = input("TEST ENTER: ")
        conn.sendall(msg.encode("utf-8"))



        
def receive(conn):
    while data := conn.recv(1024):
        print(data.decode("utf-8"))


if __name__ == "__main__":
    test()