import socketio

# Créer une instance de client SocketIO
sio = socketio.Client()

# Fonction qui gère la connexion au serveur
@sio.event
def connect():
    print("Connexion au serveur réussie.")

# Fonction qui gère la déconnexion du serveur
@sio.event
def disconnect():
    print("Déconnexion du serveur.")

# Fonction qui gère la réponse du serveur quand un joueur entre dans la partie
@sio.event
def entree(nom_joueur):
    print(f"{nom_joueur} est dans la partie.")

# Fonction pour gérer l'entrée d'un joueur
def entrer_dans_la_partie(nom_joueur):
    sio.emit('entree', nom_joueur)

# Connexion au serveur Flask
sio.connect('http://localhost:8888')

# Exemple d'entrée dans la partie
nom_du_joueur = input("Entrez votre nom de joueur: ")
entrer_dans_la_partie(nom_du_joueur)

# Exemple d'envoi d'un mot
mot = input("Entrez un mot à envoyer: ")
envoyer_mot(mot)

# Attente de la déconnexion
sio.wait()



#Client texte sous terminal, PHASE 1, projet Mot Le Plus Long



#code serveur avec socket, connexion
print("\n\033[1;97mJouons au Mot Le Plus Long !")
#connexion pseudo mais c'est dans le code du serveur

print("\033[1;90mEn attente de joueurs...")

#connexion d'autres joueurs (maximum 4)
#quand les 4 joueurs sont connectés, la partie commence

print("\n\n\033[0;97mTout le monde est connecté. La partie peut commencer !")
print("\n\n\033[1;95mVoici les lettres :") #génération des lettres qui s'affichent (espacées et colorées)
print("\n\033[1;97mVotre mot : \033[0m")
x = input()
#VERIFIER QUE LES LETTRES SOIENT BIEN LES MEMES QUE CELLES PROPOSEES : VERIF A FAIRE ICI OU SERVEUR ?
#if bonneslettres == False :
#   print("\nAttention, il faut  uniquement utiliser les lettres proposées.\n")
#else :
print("\n\nVous avez trouvé : " + x + ", de longueur " + str(len(x)))

#affichage des mots des joueurs, du plus long au moins long
#affichage des mots plus longs


def rejouer():
    print("\n\033[1;91mFin de partie. Voulez-vous rejouer ? [y/n]")
    rep = input()
    if rep == "y" :
        print("\033[1;90mC'est parti !\033[0m") #encore une partie
    elif rep == "n" :
        print("\033[0mBonne journée !") #break
    else :
        print("Mauvaise lettre, la demande n'est pas claire.")
        rejouer()


rejouer()

#re partie again







