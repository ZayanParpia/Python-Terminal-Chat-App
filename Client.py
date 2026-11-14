import socket 
import time

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("10.0.0.128", 5512))

msg = client.recv((1024))
print(msg.decode())

client.close()