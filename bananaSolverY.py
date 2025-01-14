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
    print("motOpti : ",motOpti)
    motTrouve = False
    tirageRestant = tirage.copy()
    n = len(motOpti)
    i = 0
    while len(tirageRestant) != 0 and i < n :
        l = motOpti[i]
        tirageRestant.remove(l) #IL faut enlever toutes les lettres des autres lettres 
        motOptiL = motoptiAvecL(tirageRestant,l)
        print("tirage : ",tirageRestant)
        print("motOpti avec "+l+" : "+motOptiL)
        if len(motOptiL) > 1 :
            motTrouve = True
        else :
            tirageRestant.append(l)
        i+=1
        #mot opti en fonction d'une lettre et des mots sans cette lettre




tirage = tirernlettre(8)
bananaSolver(tirage)