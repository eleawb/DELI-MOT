import random
import math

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


class BananaSolver :
    def __init__(self,n,optiMot):
        self.grille = [['*' for i in range(n)] for i in range (n)]
        self.largeur = n
        self.milieu = math.floor(n/2)
        self.grille[self.milieu] = list(optiMot)



    def affichage(self):
        print("[")
        for i in range (self.largeur):
            print("\t");print(self.grille[i]) 
        print("]")

    def ajouterMot(self,lettre,indiceLettre,sensAncienMot,indiceMot,ancienMot,nouveauMot):
        '''
        ajoute un mot sur les bases de l'ancien mot qui était dans le sens à partir d'une lettre
        renvoie l'indice du mot placé
        '''
        if sensAncienMot == 'horizontale':
            if self.grille[indiceMot][indiceLettre] != lettre:
                return -1
        elif sensAncienMot == 'verticale':
            if self.grille[indiceLettre][indiceMot] != lettre:
                return -1
        if sensAncienMot == 'horizontale':  
            for i in range(len(nouveauMot)):
                if self.grille[i][indiceLettre] != '*' and self.grille[i][indiceLettre] != nouveauMot[i]:
                    return -1
                self.grille[i][indiceLettre] = nouveauMot[i]
            return indiceLettre
        elif sensAncienMot == 'verticale':  
            for i in range(len(nouveauMot)):
                if self.grille[indiceLettre][i] != '*' and self.grille[indiceLettre][i] != nouveauMot[i]:
                    return -1
                self.grille[indiceLettre][i] = nouveauMot[i]
            return indiceLettre
        return True



def bananaSolver(tirage) :
    cptMots = 0
    sens = "horizontale"
    pile = []
    print("tirage : ",tirage)
    motOpti = motopti(tirage) #trouver le mot optimale avec ces lettres #sa LONGUEUR DEVIENT LA LARGEUR
    print("motOpti : "+motOpti+" de taille : ",len(motOpti))
    motTrouve = False
    finito = False
    tirageRestant = tirage.copy()
    n = len(motOpti)
    i = 0
    for lettre in motOpti:
        if lettre in tirageRestant:
            tirageRestant.remove(lettre)#IL faut enlever toutes les lettres des autres lettres 
    #print("tirage restant : ",tirageRestant)
    bs = BananaSolver(n,motOpti)
    bs.affichage()
    indiceMot = bs.milieu
    while not finito :
        #print("not finito")
        while len(tirageRestant) != 0 and i < n and not motTrouve :
            l = motOpti[i]
            motOptiL = motoptiAvecL(tirageRestant,l)
            if len(motOptiL) > 1 :
                cptMots +=1
                sens = "horizontale" if (cptMots % 2 == 0) else "verticale"
                motTrouve = True
                print("tirage restant : ",tirageRestant)
                print("motOpti avec "+l+" : "+motOptiL)

                indiceMot = bs.ajouterMot(l,i,sens,indiceMot,motOpti,motOptiL)
                print("INDICE MOT : ",indiceMot)
                bs.affichage()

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