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

#tire une liste de n lettre aleatoire permettant de creer au moins un mot present dans le dictionnaire
def tirernlettre(n):
    l = []
    for i in range(n):
        l+=genealea()
    if motopti(l)=="":
        return tirernlettre(n)
    return l


#verifie si les lettre du mot m sont contenu dans la liste de lettres l2
def lettredansmot(l2,m):
    l2_copie = l2[:]
    for v in m.upper():
        if not (v in l2_copie):
            return False
        else:
            i=0
            while i<(len(l2_copie)):
                if l2_copie[i]==v:
                    del l2_copie[i]
                    i=len(l2_copie)
                else:
                    i+=1
    return True


def motdansledico(m):
    if m.upper() not in limots:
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
                res=limots[i].upper()
        i+=1
    return res

# Connexion au serveur Flask

sio.connect('http://localhost:8888')

print("\n\033[1;95mBienvenue ! Jouons au Mot Le Plus Long :) ")

nom_du_joueur= input("\n\033[1;97mEntrez votre nom de joueur: \033[0m")

def jeu():


    liste_lettres = tirernlettre(8)


    print(f"\n\n\033[1;97mVoici les lettres {nom_du_joueur} : {liste_lettres}") #génération des lettres qui s'affichent (espacées et colorées)


    x = input("\n\033[1;97mEntrez votre mot : \033[0m")


    while not(motdansledico(x)):
        x=input(f"\n\033[1;97m{x.upper()} n'est pas dans le dictionnaire ! Veuillez entrer un mot existant: \033[0m")


    while not(lettredansmot(liste_lettres,x)):
        x=input(f"\n\033[1;97m{x.upper()} ne respecte pas la liste qui vous a été donné ! Veuillez entrer un nouveau mot: \033[0m")



    print("\n\033[1;97mVous avez trouvé : " + x.upper() + ", de longueur " + str(len(x)))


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
                          