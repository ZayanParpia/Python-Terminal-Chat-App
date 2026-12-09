import socket
import datetime
import queue
import threading
from datetime import datetime
import time
import os

welcome = "HELLO!"

# Limits message timing to ten-second intervals.
rate_timer = 0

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
        md_file.write(f"\n{sender} | {timestamp}: {message}\n")

# Starts the direct-message server and handles message input.
def DM_START():
    global server

    global start_timer_seconds

    global rate_limit

    rate_limit = 0

    if rate_timer == 10:
        rate_limit = 0

    SERVER = "0.0.0.0"
    PORT = 2009
    
    ADDRESS = (SERVER, PORT)

    timer_thread = threading.Thread(target=timer_seconds, daemon=True)
    timer_thread.start()

    print("TEST")

    msg_queue = queue.Queue()

    timestamp = queue.Queue()

    store_ip = queue.Queue()

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
   

    server.bind(ADDRESS)

    server.listen()

    conn, addr = server.accept()
    conn.send(welcome.encode("utf-8"))

    print(f"Connected by {addr[0]} on port {addr[1]}")
    threading.Thread(target=receive, args=(conn, addr[0]), daemon=True).start()

    while True:
        try:
            msg = input("\nENTER DM MESSAGE: ")

            if rate_limit > 10 and rate_timer < 10:
                print(f"RATE LIMITED, WAIT {10 - rate_timer} SECONDS...")

                if rate_timer == 0:
                    rate_limit = 0

            else:
                conn.sendall(msg.encode("utf-8"))

                timestamp = datetime.now().strftime("%Y-%m-%d %I:%M:%S %p")
                print(f"\nYOU | {timestamp} : {msg}")

                export_message("YOU", timestamp, msg)

                rate_limit += 1


                if msg == "!CLOSE" or msg == b"":
                
                    os._exit(0)
                    break
        except KeyboardInterrupt:
            os._exit(0)

# Receives and logs messages from the direct-message peer.
def receive(conn, peer_addr):

    while data := conn.recv(1024):

        timestamp = datetime.now().strftime("%Y-%m-%d %I:%M:%S %p")
        message = data.decode("utf-8")

        with open(file_path, "a", encoding="utf-8") as md_file:
            md_file.write(f"\n{peer_addr} | {timestamp}: {message}\n")
            md_file.flush()

        print(peer_addr)
        print(f"\n{peer_addr} | {timestamp}: {message}")


if __name__ == "__main__":
    DM_START()