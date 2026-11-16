import socket 
import time

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)


while True:

    
    try:
        server = str(input('Enter Server IP: '))

        port = int(input('Enter Port: '))

        client.connect(("10.0.0.128", 5512))

        break
    
    except socket.gaierror:
        print("Error, Try Again")
        continue
    


print(f"Connceted to 10.0.0.128...")

while True:
    msg = input('Enter Message to Send: ')
    
    client.send(msg.encode('utf-8'))

    if msg == "!CLOSE":
        client.close()
        break
    
    data = client.recv(1024)
    print(data.decode("utf-8"))



