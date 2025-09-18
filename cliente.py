import socket

cliente_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

cliente_socket.connect(("localhost", 12345))

cliente_socket.send(b"Hola, servidor")

data = cliente_socket.recv(1024)
print("Recibido cliente: ", data)

cliente_socket.close()