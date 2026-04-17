import socket
s=socket.socket()
s.connect(('127.0.0.1',9999))
file=open("received.txt","wb")
data=s.recv(1024)
while data:
    file.write(data)
    data=s.recv(1024)
print("file received")
file.close()
s.close()
