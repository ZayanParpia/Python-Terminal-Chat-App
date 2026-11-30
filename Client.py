import socket 
import time
import threading
import random
import DM
import queue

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

message = queue.Queue()
while True:
    try:
        choice = input("Choose one colour: ").lower()
        
        color = colors.get(choice, "\033[0m")


        break

    except ValueError:
        print("Invalid Color, Try Again")

def start():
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

    receive_messages = threading.Thread(target=receive, daemon=True)
    receive_messages.start()
    
    while True:
        try:

            
            msg = input()
            message.put(msg)

            if msg == "!CLOSE":
                client.close()
                break
            elif msg == "!DM":
                client.send(msg.encode('utf-8'))
                print("1. First Type !LIST to see connected IPS to send a DM request to\n2.Then type !DM:INDEX OF IP")
            else:
                client.send(msg.encode('utf-8'))
        except OSError:
            return
          


def receive():
    global client
    while True:
        try:
            data = client.recv(1024)
            data = data.decode("utf-8")
            #sender_ip, sender_port = client.getpeername()
        except ConnectionAbortedError:
            return

        #DM HANDLE
        if "DM REQUEST" in data:
            
            print(f"\n{color}\n{data}\n")

            dm_request = input("Y OR N: ").lower()
            
            if dm_request == "y":
                client.send(dm_request.encode("utf-8"))
                print(f"Connecting to DM with...")
                
                DM.test()
                client.close()


                break
                   
            else:
                print("FALSE")

        if "SERVER: DM |" in data:
            parts = data.split("|")
            dm_ip = parts[1]
            print(dm_ip)
            client.close()
            
            client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            client.connect((dm_ip, 2009))

            #DM_RECV.start()
            
            print(f"Connected to {dm_ip}...")

            


        else:
            print(f"\n{color}\n{data}\n")




start()