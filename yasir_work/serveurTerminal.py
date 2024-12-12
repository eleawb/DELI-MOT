import socket
import threading

# Adresse et port du serveur
HOST = '0.0.0.0'  # Permet à tout le monde d'y accéder
PORT = 12345

# Liste des clients connectés
clients = []

# Fonction pour envoyer un message à tous les clients
def broadcast(message, client_socket):
    for client in clients:
        if client != client_socket:
            try:
                client.send(message)
            except:
                clients.remove(client)

# Fonction pour gérer chaque client
def handle_client(client_socket):
    while True:
        try:
            # Réception du message du client
            message = client_socket.recv(1024)
            if not message:
                break
            # Affichage du message reçu et broadcast à tous les autres clients
            print(f"Message reçu: {message.decode('utf-8')}")
            broadcast(message, client_socket)
        except:
            break
    
    # Fermeture de la connexion du client
    clients.remove(client_socket)
    client_socket.close()

# Fonction principale du serveur
def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((HOST, PORT))
    server_socket.listen(4)
    print(f"Le serveur est en écoute sur {HOST}:{PORT}...")

    while True:
        client_socket, client_address = server_socket.accept()
        print(f"Nouvelle connexion de {client_address}")
        clients.append(client_socket)

        # Démarrer un thread pour gérer le client
        client_thread = threading.Thread(target=handle_client, args=(client_socket,))
        client_thread.start()

if __name__ == "__main__":
    start_server()