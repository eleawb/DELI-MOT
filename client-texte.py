#Client texte sous terminal, PHASE 1, projet Mot Le Plus Long

import socketio

import random

import sys

# Créer une instance de client SocketIO
sio = socketio.Client()

#creer une liste contenant tout les mots dans listemotsfr.txt
with open('listemotfr.txt', 'r', encoding='utf-8') as file:
    limots = [line.strip() for line in file]

#liste des lettre et leur probabilite d'etre tiree
lettres = ["A","A","A","A","A","A","A","A","A","B","B","C","C","D","D","D","E","E","E","E","E","E","E","E","E","E","E","E","E",
"E","E","F","F","G","G","H","H","I","I","I","I","I","I","I","I","J","K","L","L","L","L","L","M","M","M","N","N","N","N","N","N",
"O","O","O","O","O","O","P","P","Q","R","R","R","R","R","R","S","S","S","S","S","S","T","T","T","T","T","T","U","U","U","U","U",
"U","V","V","X","Y","Z","Z"
]

#tire une lettre aleatoire dans lettres
def genealea():
    return lettres[random.randint(0, len(lettres) - 1)] 

#tire une liste de n lettre aleatoire
def tirernlettre(n):
    l = []
    for i in range(n):
        l+=genealea()
    return l


#verifie si les lettre du mot m sont contenu dans la liste de lettres l2
def lettredansmot(l2,m):
    for v in m:
        if not (v in l2):
            return False
        else:
            i=0
            while i<(len(l2)):
                if l2[i]==v:
                    del l2[i]
                    i=len(l2)
                else:
                    i+=1
    return True

def motdansledico(m):
    if m not in limots:
        return False
    else:
        return True

#retourne le mot optimal selon la liste de lettre l et contenu dans limots
def motopti(l):
    res=""
    i = 0
    while i<(len(limots)-1):
        if len(limots[i])>len(res) and len(limots[i])<=len(l):
            copiel=list(l)
            if lettredansmot(copiel,limots[i]):
                res=limots[i]
        i+=1
    return res

# Connexion au serveur Flask

sio.connect('http://localhost:8888')

print("\n\033[1;95mBienvenue ! Jouons au Mot Le Plus Long :) ")

def jeu():

#connexion pseudo
nom_du_joueur = input("\n\033[0mEntrez votre nom de joueur: ")
entrer_dans_la_partie(nom_du_joueur)

# Fonction qui gère la réponse du serveur quand un joueur entre dans la partie
@sio.event
def entree(nom_joueur):
    print(f"{nom_joueur} est dans la partie.")

print("\033[1;90mEn attente de joueurs...")

# Attente de la déconnexion
sio.wait()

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


    bestword = motopti(liste_lettres)

    if len(x)==len(bestword):
        print("Bravo, Vous avez trouvé le mot optimal !")
    else:
        print(f"\033[1;97mBien essayé ! Le mot optimal était {bestword}, de longueur " + str(len(bestword)))



    print("\n\033[1;95mFin de partie. Voulez-vous rejouer ? [y/n]")
    rep = input()

    while rep != "y" and rep!= "n":
        print("\033[1;95mMauvaise lettre, la demande n'est pas claire.")
        rep=input()

    if rep == "n" :
        print("\033[1;95mBonne journée !\033[0m") 
        sys.exit()
        
    else:
        print("\033[1;95mC'est parti !\033[0m") #encore une partie
        jeu()


jeu()





