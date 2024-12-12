import socket

# Adresse du serveur (à remplacer par l'adresse IP de votre serveur)
HOST = '162.38.86.154'  # Adresse IP de votre serveur
PORT = 12345  # Même port que celui utilisé par le serveur

# Création du socket client
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    # Connexion au serveur
    client_socket.connect((HOST, PORT))
    print("Connexion réussie au serveur !")

    # Réception du message de bienvenue
    welcome_message = client_socket.recv(1024).decode()
    print("Message du serveur:", welcome_message)

except Exception as e:
    print(f"Erreur de connexion : {e}")
finally:
    client_socket.close()
