import socket
s=socket.socket()
s.bind(('0.0.0.0',9999))
s.listen(1)
print("waiting for connection")
conn,addr = s.accept()
print("connected to",addr)
file=open("program.txt","rb")
data = file.read(1024)
while data:
    conn.send(data)
    data=file.read(1024)
print("file sent")
file.closed
conn.close()
