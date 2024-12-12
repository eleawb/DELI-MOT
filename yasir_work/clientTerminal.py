import socket

HOST = '162.38.86.154'  # Remplacez par l'adresse IP du serveur
PORT = 12345  # Le même port que celui utilisé par le serveur

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    client_socket.connect((HOST, PORT))
    print("Connexion réussie au serveur !")
except Exception as e:
    print(f"Erreur de connexion : {e}")
