import socket 
import threading
from datetime import datetime
import queue
import os
import time

rate_timer = 0

# Limits message timing to ten-second intervals.
def timer_seconds():
    global rate_timer
    rate_timer = 0
    while True:
        try:
            time.sleep(1)
            rate_timer += 1

            if rate_timer >= 10:
                rate_timer = 0
        except ConnectionAbortedError:
            break

dm_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

ip_address = queue.Queue()

# Export setup
folder = "EXPORT"
os.makedirs(folder, exist_ok=True)

file_path = os.path.join(folder, "EXPORT.md")

if os.path.exists(file_path):
  today = datetime.now().strftime("%Y-%m-%d")
  file_path = os.path.join(folder, f"EXPORT_{today}.md")

# Writes one direct message to the export log.
def export_message(sender, timestamp, message):
    with open(file_path, "a", encoding="utf-8") as md_file:
        md_file.write(f"{timestamp} | {sender}: {message}\n")
        md_file.flush()

# Connects to the direct-message peer and handles message input.
def start(dm_ip):
    global rate_limit

    rate_limit = 0

    if rate_timer == 10:
        rate_limit = 0

    dm_socket.connect((dm_ip, 2009))

    print(f"Connceted to {dm_ip}...")
    ip_address.put(dm_ip)

    timer_thread = threading.Thread(target=timer_seconds, daemon=True)
    timer_thread.start()

    receive_messages = threading.Thread(target=receive, daemon=True)
    receive_messages.start()

    while True:
        try:

            msg = input("ENTER DM MESSAGE: ")

            if rate_limit > 10 and rate_timer < 10:
                print(f"RATE LIMITED, WAIT {10 - rate_timer} SECONDS...")
                if rate_timer == 0:
                    rate_limit = 0
            else:
                dm_socket.send(msg.encode("utf-8"))
                now = datetime.now().strftime("%Y-%m-%d %I:%M:%S %p")
                print(f"\nYOU | {now}: {msg} ")
                export_message("YOU", now, msg)
                rate_limit += 1

            if msg == "!CLOSE" or msg == b"":
                os._exit(0)
                break
    
                

        except OSError:
            pass

# Receives and logs messages from the direct-message peer.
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