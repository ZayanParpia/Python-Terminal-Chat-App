import socket 

SERVER = "10.0.0.128"
PORT = 5512
ADDRESS = (SERVER, PORT)

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(ADDRESS)

msg = "hello!"

def start():
    server.listen()
    conn, addr = server.accept()
    print(f"{addr} Connected")
    conn.send(msg.encode('utf-8'))
    conn.close()

start()