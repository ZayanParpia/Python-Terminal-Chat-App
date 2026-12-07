import socket 
import time
import threading
import random
import DM
import queue
import DM_RECEIVE
import os
from datetime import datetime

rate_timer = 0

timer_seconds = 0

folder = "EXPORT"
os.makedirs(folder, exist_ok=True)

file_path = os.path.join(folder, "EXPORT.md")

if os.path.exists(file_path):
  today = datetime.now().strftime("%Y-%m-%d %H:%M")
  file_path = os.path.join(folder, f"EXPORT_{today}.md")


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



client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
colors = {
    "red": "\033[31m",
    "green": "\033[32m",
    "yellow": "\033[33m",
    "blue": "\033[34m",
    "magenta": "\033[35m",
    "cyan": "\033[36m"
}
print("Available colours:", ", ".join(colors.keys()))

dm_recv = queue.Queue()

start_timer_seconds = False

msg_send = True

while True:
    try:
        choice = input("Choose one colour: ").lower()
        
        color = colors.get(choice, "\033[0m")


        break

    except ValueError:
        print("Invalid Color, Try Again")

def start():
    global start_timer_seconds
    global rate_limit
    rate_limit = 0

    if rate_timer == 10:
        rate_limit = 0

    while True:
        try:
            server = str(input('Enter Server IP: '))

            port = int(input('Enter Port: '))

            client.connect((server, port))

            
            break
        
        except socket.gaierror:
            print("Error, Try Again")
            continue
    
    print(f"Connceted to {server}...")
    timer_thread = threading.Thread(target=timer_seconds, daemon=True)
    timer_thread.start()
    receive_messages = threading.Thread(target=receive, daemon=True)
    receive_messages.start()
    while True:
        try:
            
            if msg_send == True:
                #print(f"msg_send status : {msg_send}")

                msg = input("ENTER MESSAGE TO SERVER: ")
                    
                if msg == "!CLOSE":
                    client.send(msg.encode("utf-8"))
                    client.close()
                    break
                elif msg == "!DM":
                    client.send(msg.encode('utf-8'))
                    print("1. First Type !LIST to see connected IPS to send a DM request to\n2.Then type !DM:INDEX OF IP")
                elif msg == "!DM:":
                    print("You can't send just !DM: to the server, choose an IP to DM using !LIST and !DM:[INDEX]...")
                    
                elif msg in ("SERVER: DM |", "DM REQUEST"):
                    print("This Message is only for the server to send...")

                else:
                    
                    if rate_limit > 10 and rate_timer < 10:
                        print(f"RATE LIMITED, WAIT {10 - rate_timer} SECONDS...")
                        if rate_timer == 0:
                            rate_limit = 0
                    else:
                        client.send(msg.encode('utf-8'))
                        rate_limit += 1
                    
                if not msg_send:
                    print("MSG DISABLE")
                    start_timer_seconds = True

                if start_timer_seconds == True:
                        while True:
                            time.sleep(0.5)

    
                

        except OSError:
            pass
            #return



def receive():
    global client
    global msg_send 
    while True:
        try:
            if msg_send == True:
                data = client.recv(1024)
                data = data.decode("utf-8")
                with open(file_path, "a", encoding="utf-8") as md_file:
                    md_file.write(f"{data}\n")

            else:
                print("Recv is now disabled")
        except ConnectionAbortedError:
            return

        #DM HANDLE
        if "DM REQUEST" in data:
            
            print(f"\n{color}\n{data}\n")

            dm_request = input("Y OR N: ").lower()
            
            if dm_request == "y":
                client.send(dm_request.encode("utf-8"))
                msg_send = False

                client.close()
                
                DM.test()

                
                
                print(f"Connecting to DM with...")
                
                #print(f"msg_send status after y : {msg_send}")
                
                   
            else:
                print("FALSE")
        
        if "SERVER: DM |" in data:

            msg_send = False

            parts = data.split("|")

            dm_ip = parts[1]

            print(dm_ip)

            dm_recv.put(dm_ip)

            client.close()

            DM_RECEIVE.start(dm_ip)
        elif "SERVER:KICK" in data:
            client.close()
            print("\nYOU HAVE BEEN KICKED FROM THE SERVER...")

            

            # client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            
            # print(f"Connecting to {dm_ip}...")

            # client.connect((dm_ip, 2009))


        else:
            print(f"\n{color}\n{data}\n")




start()