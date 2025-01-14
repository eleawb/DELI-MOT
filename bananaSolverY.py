import random

with open('listemotfr.txt', 'r', encoding='utf-8') as file:
    limots = [line.strip() for line in file]

lettres = ["A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "B", "B", "C", "C", "D", "D", "D", "E", "E", "E", "E", "E",
        "E", "E", "E", "E", "E", "E", "E", "E", "E", "E", "E", "E", "E", "E", "E", "F", "F", "G", "G", "H", "H", "I", "I", "I", "I",
        "I", "I", "I", "I", "J", "K", "L", "L", "L", "L", "L", "M", "M", "M", "N", "N", "N", "N", "N", "O", "O", "O", "O", "O",
        "P", "P", "Q", "R", "R", "R", "R", "S", "S", "S", "S", "S", "S", "T", "T", "T", "T", "T", "U", "U", "U", "U", "U", "V",
        "V", "X", "Y", "Z", "Z"]

def genealea():
    return lettres[random.randint(0, len(lettres)-1)] 

# Fonction permettant de tirer une liste de n lettres aléatoires
def tirernlettre(n):
    l = []
    for i in range(n):
        l += genealea()
    return l

def lettredansmot(tirage, m):
    for v in m:
        if not (v in tirage):
            return False
        else:
            i = 0
            while i < (len(tirage)):
                if tirage[i] == v:
                    del tirage[i]
                    i = len(tirage)
                else:
                    i += 1
    return True


def motopti(tirage):
    res = ""
    i = 0
    while i < (len(limots) - 1):
        if len(limots[i]) > len(res) and len(limots[i]) <= len(tirage):
            l2 = []
            for v in tirage:
                l2.append(v)
            if lettredansmot(l2, limots[i]):
                res = limots[i]
        i += 1    
    return res


def motoptiAvecL(tirage,l):
    res = ""
    i = 0
    while i < (len(limots) - 1):
        if len(limots[i]) > len(res) and len(limots[i]) <= len(tirage) and l in limots[i] :
            l2 = []
            for v in tirage:
                l2.append(v)
            if lettredansmot(l2, limots[i]):
                res = limots[i]
        i += 1    
    return res






def bananaSolver(tirage) :
    print("tirage : ",tirage)
    motOpti = motopti(tirage) #trouver le mot optimale avec ces lettres #sa LONGUEUR DEVIENT LA LARGEUR
    print("motOpti : "+motOpti+" de taille : ",len(motOpti))
    motTrouve = False
    finito = False
    tirageRestant = tirage.copy()
    n = len(motOpti)
    i = 0
    l = motOpti[i]
    for lettre in motOpti:
        if lettre in tirageRestant:
            tirageRestant.remove(lettre)#IL faut enlever toutes les lettres des autres lettres 
    #print("tirage restant : ",tirageRestant)
    while not finito :
        #print("not finito")
        while len(tirageRestant) != 0 and i < n and not motTrouve :
            l = motOpti[i]
            motOptiL = motoptiAvecL(tirageRestant,l)
            if len(motOptiL) > 1 :
                motTrouve = True
                print("tirage restant : ",tirageRestant)
                print("motOpti avec "+l+" : "+motOptiL)

            #n = len(motOpti)
            #print("tirage : ",tirageRestant)
            i+=1
        #print("taille du tirage restant : ",len(tirageRestant))
        if len(tirageRestant)== 0 :
            finito = True
        else :
            if motTrouve :
                motOpti = motOptiL
                for lettre in motOpti:
                    if lettre in tirageRestant:
                        tirageRestant.remove(lettre)
                i = 0
                n = len(motOpti)
                motTrouve = False
            else :
                print("PLUS RIEN")
                finito = True



tirage = tirernlettre(40)
bananaSolver(tirage)