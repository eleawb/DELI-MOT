import random

#creer une liste contenant tout les mots dans listemotsfr.txt
with open('listemotfr.txt', 'r', encoding='utf-8') as file:
    limots = [line.strip() for line in file]

#liste des lettre et leur probabilite d'etre tiree
lettres = ["A","A","A","A","A","A","A","A","A","B","B","C","C","D","D","D","E","E","E","E","E","E","E","E","E","E","E","E","E",
"E","E","F","F","G","G","H","H","I","I","I","I","I","I","I","I","J","K","L","L","L","L","L","M","M","M","N","N","N","N","N","N",
"O","O","O","O","O","O","P","P","Q","R","R","R","R","R","R","S","S","S","S","S","S","T","T","T","T","T","T","U","U","U","U","U",
"U","V","V","W","X","Y","Z","Z"
]

#tire une lettre aleatoire dans lettres
def genealea():
    return lettres[random.randint(0, len(lettres)-1)] 
#compléxité en O(1)

#tire une consonne aleatoire dans lettres
def genealeaconsonne():
    a = lettres[random.randint(0, len(lettres))] 
    while not (a in ["B", "C", "D", "F", "G", "H", "J", "K", "L", "M", "N", "P", "Q", "R", "S", "T", "V", "W", "X", "Z"]):
        a= lettres[random.randint(0, len(lettres))] 
    return a 
#compléxité en O(1)

#tire une voyelle aleatoire dans lettres
def genealeavoyelle():
    a = lettres[random.randint(0, len(lettres))] 
    while not (a in ["A", "E", "I", "O", "U","Y"]):
        a = lettres[random.randint(0, len(lettres))] 
    return a 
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


def motdansledico(m):
    if m not in limots:
        return False
    else:
        return True
#compléxité en O(1)
        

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


#retourne le nombre de point que reprsente le mots m
def ptsdansmots(m):
    pts=0
    for v in m.upper():
        if v in ["A", "E", "I", "O", "U","Y"]:
            pts+=5
        else:
            pts+=3
    return pts
#complexité en O(len(m))

#retourne le mot qui represente le plus de points selon la liste de lettre l et contenu dans limots
def motplusdepts(l):
    pts=0
    res=""
    i = 0
    while i<(len(limots)-1):
        if len(limots[i])<=len(l):
            copiel=list(l)
            if lettredansmot(copiel,limots[i]):
                a = ptsdansmots(limots[i])
                if a>pts:
                    res=limots[i].upper()
                    pts=a
        i+=1
    return res
#complexité en O(len(limots)*len(l)*O(lettredansmots())*O(ptsdansmots()))

#initialiser une liste [""] de longueur n joueurs pour recuperer les propositions de chaque joueur
#donee la liste du ou (si égalité) des mots les plus optimaux parmi une liste de mots selon une liste de lettres
def motoptigagnant(l,ll):
    res = []
    mg=""
    njg=-1
    for i,m in enumerate(l):
        copiell=list(ll)
        if not (lettredansmot(copiell,m)) or not ((m.upper() in limots) or (m.lower() in limots)): #si le mot du joueur i n'est pas formé uniquement des lettres de tirées il est remplacé par "" ou n'est pas dans le dictionnaire limots
            l[i]=""                             
    for j in range(len(l)):
        if len(l[j])>len(mg):
            mg=l[j]             #trouve le ou les mots optimaux dans la liste et les renvois
            njg=j
            res = [mg.upper()]
        elif len(l[j])==len(mg):
            res.append(l[j].upper())
    return res          
#compléxité en O(len(l)*O(lettredansmot())

#initialiser une liste [""] de longueur n joueurs pour recuperer les propositions de chaque joueur
#donee la liste du ou (si égalité) des mots rapportant le plus de points parmi une liste de mots selon une liste de lettres
def motptsgagnant(l,ll):
    res = []
    mg=""
    njg=-1
    for i,m in enumerate(l):
        copiell=list(ll)
        if not (lettredansmot(copiell,m)) or not ((m.upper() in limots) or (m.lower() in limots)): #si le mot du joueur i n'est pas formé uniquement des lettres de tirées il est remplacé par "" ou n'est pas dans le dictionnaire limots
            l[i]=""                             
    for j in range(len(l)):
        if ptsdansmots(l[j])>ptsdansmots(mg):
            mg=l[j]             #trouve le ou les mots rapportant le plus de points dans la liste et les renvois
            njg=j
            res = [mg.upper()]
        elif len(l[j])==len(mg):
            res.append(l[j].upper())
    return res          
#compléxité en O(len(l)*O(lettredansmot())

#changemement de dictionnaire utilisé
def changementdelangue(langue):
    global limots
    if langue=="anglais":
        with open('listemotsanglais.txt', 'r', encoding='utf-8') as file:
            limots = [line.strip() for line in file]
    elif langue=="espagnol":
        with open('listemotsespagnols.txt', 'r', encoding='utf-8') as file:
            limots = [line.strip() for line in file]
    elif langue=="francais":
        with open('listemotfr.txt', 'r', encoding='utf-8') as file:
            limots = [line.strip() for line in file]
#compléxité en O(1)

###########################FONCTIONS OPTIMOT############################################ 

#permet de verifier si les mots dans les tableau contenu dans tt sont corrects
def optimot_tableaudet_correct(tt):
    copiett = list(tt)
    for t in copiett:
        if len(t)!=1:               #si le tableau est de constitue d'une seul lettre alors c'est une des lettre tiree par le jeu donc on n'analyse pas
            mot=""
            for l in t:
                mot+=l
            if not(motdansledico(mot)):     #on verifie si le mot formé par les lettres de t est juste
                return False
    return True
#compléxité en O(len(tt)*len(tt[i]))


def remplacemot(ttp,ttl):
    for i in range(len(ttp)-1):
        if ttp[i]!=ttl[i]:
            mot=""                  ##############pas fini
            for v in ttl[i]:
                mot+=v
            if motdansledico(mot):
                del ttp[i]
    return ttp






print(remplacemot([["C","H","A","T","T","E",],["C","H","A","T"],["R"],["E"]],[["C","H","A","S","T","E",],["C","H","A","T"],["R"],["E"]]))
print(optimot_tableaudet_correct([["A","A","S"],["E"],["F"],["R"],["C","H","A","U","S","S","E","T","T","E"]]))

"""
changementdelangue("francais")
print(limots)
a = tirernlettre(8)
print(a)
print(lettredansmot(["C","H","I","E","N","E"], "CHIENNE"))
print("mot opti : ", motopti(a))
print("mot plus de pts : ", motplusdepts(a))
print(motoptigagnant(["CHAT", "chaste", "CHATTE", "chaussetete"], ["C","H","A","U","S","S","E","T","T","E"]))
print("mot opti : ", motopti(['E', 'E', 'S', 'A', 'H', 'L', 'U', 'E']))
"""
