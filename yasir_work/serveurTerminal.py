import socket

# Adresse du serveur
HOST = '0.0.0.0'  # Accepte les connexions de toutes les interfaces réseau
PORT = 12345  # Port d'écoute

# Création du socket serveur
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))  # Liaison à l'adresse et au port

# Mise en écoute des connexions (5 connexions en attente)
server_socket.listen(5)
print(f"Le serveur écoute sur {HOST}:{PORT}...")

while True:
    try:
        # Acceptation de la connexion d'un client
        client_socket, client_address = server_socket.accept()
        print(f"Connexion acceptée de {client_address}")

        # Envoi d'un message de bienvenue
        client_socket.sendall("Bienvenue sur le serveur !".encode())

        # Fermeture de la connexion avec ce client
        client_socket.close()
    except Exception as e:
        print(f"Erreur dans la gestion de la connexion : {e}")
