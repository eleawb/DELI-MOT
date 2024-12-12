import socket
import threading

# Adresse et port du serveur
HOST = '127.0.0.1'  # Adresse du serveur (à changer avec l'adresse IP du serveur)
PORT = 12345

# Fonction pour recevoir des messages du serveur
def receive_messages(client_socket):
    while True:
        try:
            message = client_socket.recv(1024)
            if message:
                print(f"\nMessage reçu: {message.decode('utf-8')}")
        except:
            print("Erreur lors de la réception du message.")
            break

# Fonction pour envoyer des messages au serveur
def send_messages(client_socket):
    while True:
        message = input("Entrez votre message: ")
        if message:
            client_socket.send(message.encode('utf-8'))

# Fonction principale du client
def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((HOST, PORT))
    print("Connecté au serveur!")

    # Lancer un thread pour recevoir les messages
    receive_thread = threading.Thread(target=receive_messages, args=(client_socket,))
    receive_thread.start()

    # Lancer un thread pour envoyer les messages
    send_thread = threading.Thread(target=send_messages, args=(client_socket,))
    send_thread.start()

if __name__ == "__main__":
    start_client()
