import socket

HOST = '0.0.0.0'  # Accepte les connexions sur toutes les interfaces réseau
PORT = 12345

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))

server_socket.listen(5)
print(f"Serveur en écoute sur {HOST}:{PORT}...")

while True:
    client_socket, client_address = server_socket.accept()
    print(f"Connexion acceptée de {client_address}")
    client_socket.sendall("Bienvenue sur le serveur !".encode())
    client_socket.close()
