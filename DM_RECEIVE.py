import socket 
import threading
from datetime import datetime
import queue
import os

dm_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

ip_address = queue.Queue()


def start(dm_ip):
    dm_socket.connect((dm_ip, 2009))
            
    
    print(f"Connceted to {dm_ip}...")
    ip_address.put(dm_ip)

    receive_messages = threading.Thread(target=receive, daemon=True)
    receive_messages.start()

    while True:
        try:

            msg = input("ENTER DM MESSAGE: ")
            dm_socket.send(msg.encode("utf-8"))
            now = datetime.now().strftime("%I:%M:%S %p")
            print(f"\nYOU | {now}: {msg} ")
            
                
            if msg == "!CLOSE" or msg == b"":
                os._exit(0)
                break
    
                

        except OSError:
            pass
            #return



def receive():
    global dm_socket
    global msg_send 
    while True:

        data = dm_socket.recv(1024)
        now = datetime.now().strftime("%I:%M:%S %p")


        data = data.decode("utf-8")
        
        
        print(f"\nDM USER | {now}: {data} ")