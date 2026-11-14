import socket 

SERVER = "10.0.0.128"
PORT = 5512
ADDRESS = (SERVER, PORT)

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(ADDRESS)


def start():
    server.listen()
    conn, addr = server.accept()
    print(f"{addr[0]} Connected")

    while True:
        msg = conn.recv(1024)
        print(f"{addr[0]}: {msg.decode()}")



start()