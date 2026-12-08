
"""

Zayan Parpia
Finished on Dec 8, 2026

Server.py

This File creates a server for the project that allows other clients 
to connect to on port 5512.

"""
import socket 
import threading
import queue
from datetime import datetime
import os


# Export setup
folder = "EXPORT"
os.makedirs(folder, exist_ok=True)

file_path = os.path.join(folder, "EXPORT.md")

if os.path.exists(file_path):
  today = datetime.now().strftime("%Y-%m-%d")
  file_path = os.path.join(folder, f"EXPORT_{today}.md")


# Server setup
SERVER = str(input('Enter IP: '))
PORT = 5512
print(f"Server Started on ip SERVER: {SERVER} \nPORT: {PORT}")
ADDRESS = (SERVER, PORT)
LIST_IP = queue.Queue()
DM = False
EXPORT = False

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(ADDRESS)

connections = []
ip_addresses = []

pending_dm_lock = threading.Lock()

msg = b""

msg_queue = queue.Queue()

# Queues for sharing message data between threads
store_ip = queue.Queue()
timestamp = queue.Queue()

# Receives and processes commands and messages from one client.
def handle_client(conn, addr):

    while True:

        try:
            msg = conn.recv(1024)

            msg_queue.put(msg.decode("utf-8"))
            store_ip.put(addr[0])
            timestamp.put(datetime.now())
            print(f"{addr[0]}: {msg.decode()}")

            if msg == b"!CLOSE" or msg == b"":
                remove_ip = connections.index(conn)
                print(ip_addresses)
                print(f"REMOVE IP VAR: {remove_ip}")

                connections.remove(conn)
                ip_addresses.pop(remove_ip)
                print(ip_addresses)
                conn.close()
                
                print(f"{addr[0]} Disconnected...")
                return
            
            elif msg == b"!LIST": 
                for index, element in enumerate(ip_addresses):
                    ips = f"[{index}]: {element}"

                    ip_message = ips + " is Connected..."
                    conn.send(ip_message.encode("utf-8"))
            
            elif b"!DM:" in msg:
                dm_msg = msg.decode("utf-8")
                try:
                    
                    if isinstance(int(dm_msg.split(":")[1]), int):

                        dm_ip = dm_msg.split(":")
                        dm_ip = dm_ip[1]
                        print(dm_ip)
                        index = int(dm_ip)

                        if 0 <= index < len(connections):
                            conn_ip = connections[index]

                            
                            DM_REQUEST = f"\nDM REQUEST From {ip_addresses[index]}. Press Enter and then Y/N to Accept or Deny"
                            conn_ip.send(DM_REQUEST.encode("utf-8"))

                            target_socket = connections[index]
                            response = connections[index].recv(1024)
                            
                            if response == b"y":

                                dm_send = f"SERVER: DM |{ip_addresses[index]}"
                                conn.send(dm_send.encode("utf-8"))

                            elif response == b"n":

                                dm_send = "\nHe said no lol"
                                conn.send(dm_send.encode("utf-8"))

                            
                            else:
                                print("REJECTED")
                                dm_send = "\nHe said no lol"
                                conn.send(dm_send.encode("utf-8"))
                except ValueError:
                    conn.send(b"Invalid DM Input")



        except ConnectionResetError or ConnectionAbortedError:
            remove_ip = connections.index(conn)
            connections.remove(conn)

            ip_addresses.pop(remove_ip)

            
            conn.close()

            
            print(f"{addr[0]} Disconnected...")
            
            return


     
    
# Broadcasts queued messages to clients and writes them to the export log.
def broadcast():

    while True:
        time_format = timestamp.get().strftime("%Y-%m-%d %I:%M:%S %p")
        msg = f"\n{store_ip.get()} | {time_format}: {msg_queue.get()}"
        with open(file_path, "a", encoding="utf-8") as md_file:
            md_file.write(f"{msg}\n")
        
        for nodes in connections:
            conn = nodes
            conn.send(msg.encode("utf-8"))

# Starts background threads and accepts incoming client connections.
def start():
    server.listen()
    server_commands_thread = threading.Thread(target=server_commands, daemon=True).start()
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

# Processes commands entered on the server console.
def server_commands():
    
    while True:
        server_command = input('Enter Server Command: ')

        if server_command == "!LIST": 

            for index, element in enumerate(ip_addresses):
                server_ip_list = f"[{index}]: {element}"
                print(server_ip_list)
                
        elif "!KICK:" in server_command:
            kick_ip = server_command.split(":")[1]
            
            conn = connections[int(kick_ip)]
            conn.send(b"SERVER:KICK")
            
        
start()