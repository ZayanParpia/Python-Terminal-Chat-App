import socket 
import threading
from datetime import datetime
import queue
import os

dm_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

ip_address = queue.Queue()

folder = "EXPORT"
os.makedirs(folder, exist_ok=True)

file_path = os.path.join(folder, "EXPORT.md")

if os.path.exists(file_path):
  today = datetime.now().strftime("%Y-%m-%d")
  file_path = os.path.join(folder, f"EXPORT_{today}.md")


def export_message(sender, timestamp, message):
    with open(file_path, "a", encoding="utf-8") as md_file:
        md_file.write(f"{timestamp} | {sender}: {message}\n")
        md_file.flush()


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
            now = datetime.now().strftime("%Y-%m-%d %I:%M:%S %p")
            print(f"\nYOU | {now}: {msg} ")
            export_message("YOU", now, msg)
            
                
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
        if not data:
            return

        data = data.decode("utf-8")
        now = datetime.now().strftime("%Y-%m-%d %I:%M:%S %p")

        export_message("DM USER", now, data)
        print(f"\nDM USER | {now}: {data} ")