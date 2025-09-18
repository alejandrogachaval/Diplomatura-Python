import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

HOST = "localhost"
PORT = 12345

server_socket.bind((HOST, PORT))

server_socket.listen(1)
print("Esperando conexion con puerto ", PORT)

while True:
    cliente_socket, direccion = server_socket.accept()
    print("Conectado a ", direccion)
    data = cliente_socket.recv(1024)
    if not data:
        print("No hay datos")
        break
    print("Recibido servidor: ", data)
    cliente_socket.send(data)