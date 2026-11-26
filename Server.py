import socket 
import threading
import queue
from datetime import datetime

SERVER = "10.0.0.128"
PORT = 5512
ADDRESS = (SERVER, PORT)

LIST_IP = queue.Queue()
DM = False
EXPORT = False

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(ADDRESS)

connections = []
ip_addresses = []

msg = b""

msg_queue = queue.Queue()

#Message Reciving and Broadcasting 

store_ip = queue.Queue()

timestamp = queue.Queue()

def handle_client(conn, addr):

    while True:

        try:
            msg = conn.recv(1024)

            msg_queue.put(msg.decode("utf-8"))

            store_ip.put(addr[0])

            timestamp.put(datetime.now())

            print(f"{addr[0]}: {msg.decode()}")

            if msg == b"!CLOSE" or msg == b"":
                connections.remove(conn)
                conn.close()
                
                print(f"{addr[0]} Disconnected...")
                return
            
            elif msg == b"!LIST": 
                for index, element in enumerate(ip_addresses):
                    ips = f"[{index}]: {element}"

                #ips = "\n".join(ip for ip in ip_addresses)
                    ip_message = ips + " is Connected..."
                    conn.send(ip_message.encode("utf-8"))
            
            elif b"!DM:" in msg:

                dm_msg = msg.decode("utf-8")

                dm_ip = dm_msg.split(":")

                dm_ip = dm_ip[1]
                print(dm_ip)
                index = int(dm_ip)

                print(f"{type(index)}: {index}")

                if 0 <= index < len(connections):
                    conn_ip = connections[index]
                    DM_REQUEST = f"\nDM REQUEST From {ip_addresses[index]}. Press Enter and then Y/N to Accept or Deny"
                    conn_ip.send(DM_REQUEST.encode("utf-8"))

                    print(connections[index])
                    target_socket = connections[index]

                    #DEBUG
                    print(target_socket)
                    print(f"Conn: {conn}")
                    print(f"CONNECTIONS DM_IP: {connections[int(dm_ip)]}")

                    print("waiting for response...")
                    msg = conn.recv(1024)
                    msg.decode("utf-8")
                
                    # LATER WORK ON SENDING IP
                    # if target_socket == connections[int(dm_ip)] and msg == b"y":
                    #     print("Accepted")
                    #     msg = conn.recv(1024)
                    #     accepted_dm_socket = msg.decode('utf-8')
                        
                    #     print(f"\nSERVER AND PORT: {accepted_dm_socket}")
                        
                    #     ip_send = f"10.0.0.128 IP: {ip_addresses[index]}"

                    #     conn_ip.send(ip_send.encode("utf-8"))



        except ConnectionResetError or ConnectionAbortedError:

            connections.remove(conn)
            

            conn.close()
            
            print(f"{addr[0]} Disconnected...")
            
            return
            
def broadcast():

    while True:

        time_format = timestamp.get().strftime("%Y-%m-%d %I:%M:%S %p")
        msg = f"\n{store_ip.get()} | {time_format}: {msg_queue.get()}"
        
        for nodes in connections:
            conn = nodes
            conn.send(msg.encode("utf-8"))
            
def start():
    server.listen()

    boradcast_thread = threading.Thread(target=broadcast, daemon=True).start()
    
    while True:
        conn, addr = server.accept()

        print(f"Connected: {addr[0]}")

        connections.append(conn)
        print(connections)
        ip_addresses.append(addr[0])

        print(f"LIST: {connections}")
        
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        

        print(f"{addr[0]} Connected")

        thread.start()

start()