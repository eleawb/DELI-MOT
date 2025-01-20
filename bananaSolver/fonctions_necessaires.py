import random

#creer une liste contenant tout les mots dans listemotsfr.txt
with open('listemotfr.txt', 'r', encoding='utf-8') as file:
    limots = [line.strip() for line in file]

#liste des lettre et leur probabilite d'etre tiree
lettres = ["A","A","A","A","A","A","A","A","A","A","A","A","A","A","B","B","B","C","C","C","C","D","D","D","D","E","E","E","E","E","E","E","E","E","E","E","E","E","E","E","E","E","E","E","E","E",
           "F","F","F","G","G","H","H","I","I","I","I","I","I","I","I","I","I","I","I","J","K","L","L","L","L","L","L","L","M","M","M","M","N","N","N","N","N","N",
            "N","N","N","O","O","O","O","O","O","O","O","O","P","P","P","Q","R","R","R","R","R","R","R","R","R","S","S","S","S","S","S","S","S","S","T","T","T","T","T","T","T","T","T","U","U","U","U","U",
            "U","U","U","U","V","V","V","W","X","Y","Z","Z"
            ]

#tire une lettre aleatoire dans lettres
def genealea():
    return lettres[random.randint(0, len(lettres)-1)] 
#compléxité en O(1)

#tire une liste de n lettre aleatoire permettant de creer au moins un mot present dans le dictionnaire
def tirernlettre(n):
    l = []
    for i in range(n):
        l+=genealea()
    if motopti(l)=="":
        return tirernlettre(n)
    return l
#compléxité en O(n)


#verifie si les lettre du mot m sont contenu dans la liste de lettres l2
def lettredansmot(l2,m):
    l2copie=list(l2)
    for v in m.upper():
        if not (v in l2copie):
            return False
        else:
            i=0
            while i<(len(l2copie)):
                if l2copie[i]==v:
                    del l2copie[i]
                    i=len(l2copie)
                else:
                    i+=1
    return True
#compléxité en O(len(l2)*len(m))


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
#compléxité en O(len(limots) * len(l) * len(limots[i]))