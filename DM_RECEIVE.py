import socket 
import threading

dm_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)


def start(dm_ip):
    dm_socket.connect((dm_ip, 2009))
            
    
    print(f"Connceted to {dm_ip}...")

    receive_messages = threading.Thread(target=receive, daemon=True)
    receive_messages.start()

    while True:
        try:

            msg = input("ENTER MESSAGE DM: ")
            dm_socket.send(msg.encode("utf-8"))
                
            if msg == "!CLOSE":
                dm_socket.close()
                break
    
                

        except OSError:
            pass
            #return



def receive():
    global dm_socket
    global msg_send 
    while True:

        data = dm_socket.recv(1024)

        data = data.decode("utf-8")

        print(f"DM SENT {data}")