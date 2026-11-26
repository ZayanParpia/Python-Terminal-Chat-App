import socket
import datetime
import queue


def test():
    SERVER = "0.0.0.0"
    PORT = 2009
    ADDRESS = (SERVER, PORT)

    msg_queue = queue.Queue()

    timestamp = queue.Queue()

    store_ip = queue.Queue()

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
   

    server.bind(ADDRESS)

    server.listen()

    print(server)

    print(server.getsockname())

    conn, addr = server.accept()
    with conn:
        print(f"Connected by {addr[0]} on port {addr[1]}")
        while True:
            data = conn.recv(1024)  # Read from conn, not s
            if not data:
                break
            conn.sendall(data)  # Reply using conn


# def handle_dm(conn, addr):
#     try:
#         msg = conn.recv(1024)

#         msg_queue.put(msg.decode("utf-8"))

#         store_ip.put(addr[0])

#         timestamp.put(datetime.now())

#         print(f"{addr[0]}: {msg.decode()}")
#     except:
#         pass



if __name__ == "__main__":
    test()