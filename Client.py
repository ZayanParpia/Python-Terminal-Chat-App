import socket 
import time
import threading

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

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


    while True:
        receive_messages = threading.Thread(target=receive, daemon=True)
        receive_messages.start()
        
        msg = input('Enter Message to Send: ')
        
        if msg == "!CLOSE":
            client.close()
            break
        else:
            client.send(msg.encode('utf-8'))

def receive():
    while True:
        data = client.recv(1024)
        print(data.decode("utf-8"))



start()