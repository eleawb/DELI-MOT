#Client texte sous terminal, PHASE 1, projet Mot Le Plus Long

#code serveur avec socket, connexion

print("Jouons au Mot Le Plus Long !")
print("En attente de joueurs...")

#connexion d'autres joueurs (maximum 4)
#quand les 4 joueurs sont connectés, la partie commence //A FAIRE

print("\n\nTout le monde est connecté. La partie peut commencer !")
print("\n\nVoici les lettres :") #génération des lettres qui s'affichent (espacées et colorées)
print("\nVotre mot : ")
x = input()
#VERIFIER QUE LES LETTRES SOIENT BIEN LES MEMES QUE CELLES PROPOSEES : VERIF A FAIRE ICI OU AUTRE FICHIER ?
#if bonneslettres == False :
#   print("\nAttention, il faut uniquement utiliser les lettres proposées.\n")
#else :
print("\n\nVous avez trouvé : " + x + ", de longueur " + str(len(x)))

#affichage des mots des joueurs, du plus long au moins long
#affichage des mots plus longs


def rejouer():
    print("Fin de partie. Voulez-vous rejouer ? [y/n]")
    rep = input()
    if rep == "y" :
        print("C'est parti !") #encore une partie
    elif rep == "n" :
        print("Bonne journée !") #break
    else :
        print("Mauvaise lettre, la demande n'est pas claire.")
        rejouer()


rejouer()

#re partie again







