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
    pos = res.find(l) 
    print("RES : ",res) ; print("L : ",l)  
    return res,pos

def motoptiAvecLConditions(tirage,l,tabCond):
    res = ""
    i = 0
    while i < (len(limots) - 1):
        if len(limots[i]) > len(res) and len(limots[i]) <= len(tirage) and l in limots[i] and limots[i] not in tabCond :
            l2 = []
            for v in tirage:
                l2.append(v)
            if lettredansmot(l2, limots[i]):
                res = limots[i]
        i += 1 
    pos = res.find(l) 
    print("RES : ",res) ; print("L : ",l)  
    return res,pos

class BananaSolver :
    def __init__(self,n,optiMot):
        self.grille = [['*' for i in range(n)] for i in range (n*2)] #pour l'instant mais ça serait mieux dynamique
        self.largeur = n
        self.milieu = math.floor(n)
        self.grille[self.milieu] = list(optiMot)



    def affichage(self):
        print("[")
        for i in range (self.largeur*2):
            print("\t");print(self.grille[i]) 
        print("]")

    def ajouterMot(self,lettre,indiceLettreAncienMot,indiceLettreNouveauMot,sensAncienMot,indiceMot,ancienMot,nouveauMot,ligneLettreAncienMot,colonneLettreAncienMot,ligneAncienMot,colonneAncienMot):
        '''
        ajoute un mot sur les bases de l'ancien mot qui était dans le sens à partir d'une lettre
        renvoie l'indice du mot placé
        '''
        if sensAncienMot == 'horizontale':
            if self.grille[ligneLettreAncienMot][colonneLettreAncienMot] != lettre:
                print("LETTRE COMP : ",self.grille[ligneLettreAncienMot][colonneLettreAncienMot])
                print("1")
                return -1,-1
        elif sensAncienMot == 'verticale':
            if self.grille[ligneLettreAncienMot][colonneLettreAncienMot] != lettre:
                #print("2")
                return -1,-2
        if sensAncienMot == 'horizontale':

            #donc on va le mettre en verticale le nouveau
            #faudrait d'abord voir si toute la longueur est possibles
            print("LETTRE ;) : ",nouveauMot[indiceLettreNouveauMot-1])
            print("INDICE LETTRE : ",indiceLettreNouveauMot)
            if (indiceLettreNouveauMot>=1) :
                if (colonneLettreAncienMot<indiceLettreNouveauMot) :
                    print("COLONNE LETTRE : ",colonneLettreAncienMot) ; print("INDICE MOT : ",indiceLettreNouveauMot)
                    return -1,-10

                print("mot à écrire : ",nouveauMot[:indiceLettreNouveauMot])
                for i in range(1,indiceLettreNouveauMot+1):
                    print("LETTRE : ",nouveauMot[indiceLettreNouveauMot-i]," POS :",indiceMot-i,indiceLettreAncienMot)
                    if self.grille[indiceMot-i][indiceLettreAncienMot] != '*' :#and self.grille[i][indiceLettre] != nouveauMot[i]:
                        for j in range(i,1,-1): #on efface l'opération
                            self.grille[indiceMot-j][indiceLettreAncienMot] = '*'
                        print("3")
                        return -1,-3
                    self.grille[indiceMot-i][indiceLettreAncienMot] = nouveauMot[indiceLettreNouveauMot-i]
                    #self.affichage()
                print("LE RESTE DU MOT : ",nouveauMot[indiceLettreNouveauMot+1:])
                if len(nouveauMot[indiceLettreNouveauMot:])>0 :
                    for i in range (1,len(nouveauMot[indiceLettreNouveauMot+1:])+1):
                        print("LETTRE : ",nouveauMot[indiceLettreNouveauMot+i],"POS : ",indiceMot+i,indiceLettreAncienMot)
                        if self.grille[indiceMot+i][indiceLettreAncienMot] != '*' :#and self.grille[i][indiceLettre] != nouveauMot[i]:
                            for j in range(i,1,-1) :
                                self.grille[indiceMot+j][indiceLettreAncienMot] = '*'
                            print("3bis")
                            return -1,-4
                        self.grille[indiceMot+i][indiceLettreAncienMot] = nouveauMot[indiceLettreNouveauMot+i]
                        #self.affichage()
                print("AAAAAAAAAA")
            else : #le reste du mot
                print("LE RESTE DU MOT : ",nouveauMot[indiceLettreNouveauMot+1:])
                for i in range (1,len(nouveauMot[indiceLettreNouveauMot+1:])+1):
                    print("LETTRE : ",nouveauMot[indiceLettreNouveauMot+i],"POS : ",indiceMot+i,indiceLettreAncienMot)
                    if self.grille[indiceMot+i][indiceLettreAncienMot] != '*' :#and self.grille[i][indiceLettre] != nouveauMot[i]:
                        for j in range(i,1,-1):
                            self.grille[indiceMot+j][indiceLettreAncienMot] = '*'
                        print("3bis")
                        return -1,-4
                    self.grille[indiceMot+i][indiceLettreAncienMot] = nouveauMot[indiceLettreNouveauMot+i]
                    #self.affichage()
           
            return ligneAncienMot-len(nouveauMot[:indiceLettreNouveauMot]),colonneLettreAncienMot

        elif sensAncienMot == 'verticale': 
            #les cas hors limites 
            if colonneLettreAncienMot == 0 and len(nouveauMot[:indiceLettreNouveauMot])>0:
                print("out of boundary 1")
                return -1,-6
            
            if ligneLettreAncienMot == self.largeur-1 and len(nouveauMot[indiceLettreNouveauMot:])>0:
                print("LE RESTE DU MOT : ",nouveauMot[indiceLettreNouveauMot:])
                #si la lettre est en fin de mot
                print("out of boundary 2")
                return -1,-7
            #les autres cas 

            if len(nouveauMot[:indiceLettreNouveauMot])>0 :
                #donc qu'il y a des trucs à écrire à gauche
                print("mot à écrire (gauche): ",nouveauMot[:indiceLettreNouveauMot])
                for i in range(1,indiceLettreNouveauMot+1):
                    print("LETTRE : ",nouveauMot[indiceLettreNouveauMot-i],"POS : ",ligneLettreAncienMot,colonneAncienMot-i)
                    if self.grille[ligneLettreAncienMot][colonneAncienMot-i] != '*' :#and self.grille[i][indiceLettre] != nouveauMot[i]:
                        for j in range(i,1,-1):
                            self.grille[ligneLettreAncienMot][colonneAncienMot-j] = '*'
                        print("3")
                        return -1,-8
                    self.grille[ligneLettreAncienMot][colonneAncienMot-i] = nouveauMot[indiceLettreNouveauMot-i]
                    #self.affichage()
                if len(nouveauMot[indiceLettreNouveauMot:])>0 :
                    print("LE RESTE DU MOT : ",nouveauMot[indiceLettreNouveauMot+1:])
                    for i in range (1,len(nouveauMot[indiceLettreNouveauMot+1:])+1):
                        print("LETTRE : ",nouveauMot[indiceLettreNouveauMot+i]," POS : ",ligneLettreAncienMot,colonneLettreAncienMot+i)
                        if self.grille[ligneLettreAncienMot][colonneLettreAncienMot+i] != '*' :#and self.grille[i][indiceLettre] != nouveauMot[i]:
                            for j in range(i,1,-1) :
                                print("dsfd")
                            print("3bis")
                            return -1,-9
                        self.grille[ligneLettreAncienMot][colonneLettreAncienMot+i] = nouveauMot[indiceLettreNouveauMot+i]
                        #self.affichage()

            else :
                print("LE RESTE DU MOT : ",nouveauMot[indiceLettreNouveauMot+1:])
                for i in range (1,len(nouveauMot[indiceLettreNouveauMot+1:])+1):
                    print("LETTRE : ",nouveauMot[indiceLettreNouveauMot+i],"POS : ",ligneLettreAncienMot,colonneLettreAncienMot+i)
                    if self.grille[ligneLettreAncienMot][colonneLettreAncienMot+i] != '*' :#and self.grille[i][indiceLettre] != nouveauMot[i]:
                        print("3bis")
                        return -1,-9
                    self.grille[ligneLettreAncienMot][colonneLettreAncienMot+i] = nouveauMot[indiceLettreNouveauMot+i]
                    #self.affichage()

            return ligneLettreAncienMot,(colonneAncienMot-len(nouveauMot[:indiceLettreNouveauMot]))
            '''
            for i in range(len(nouveauMot)):
                if self.grille[indiceLettreAncienMot][i] != '*' and self.grille[indiceLettreAncienMot][i] != nouveauMot[i]:
                    print("4")
                    return -1
                self.grille[indiceLettreAncienMot][i] = nouveauMot[i]
            return indiceLettreAncienMot'''
        return True



def bananaSolver(tirage) :
    cptMots = 0
    sens = "horizontale"
    pile = []
    tabCond = []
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
    ligneAncienMot = bs.milieu
    colonneAncienMot = 0
    bs.affichage()
    indiceMot = bs.milieu
    while not finito :
        #print("not finito")
        while len(tirageRestant) != 0 and i < n and not motTrouve :
            l = motOpti[i]
            motOptiL,pos = motoptiAvecLConditions(tirageRestant,l,tabCond) #il faut aussi que ça renvoie l'indice de la lettre dans mot
            print("L : ",l)
            print("TIRAGE RESTANT :",tirageRestant)
            print("POS EST : ",pos)
    
            if len(motOptiL) > 1 : #and que ce mot pour cette lettre marche dans la grille
                #on a trouvé un mot optimale pour une lettre donnée
                sens = "horizontale" if (cptMots % 2 == 0) else "verticale"
                if sens == "horizontale" :
                    ligneLettreAncienMot = ligneAncienMot
                    colonneLettreAncienMot = colonneAncienMot + i
                else :
                    ligneLettreAncienMot = ligneAncienMot + i
                    colonneLettreAncienMot = colonneAncienMot
                    sens = "horizontale" if (cptMots % 2 == 0) else "verticale"
                cptMots +=1
                print("tirage restant : ",tirageRestant)
                print("motOpti avec "+l+" : "+motOptiL)
                print("I : ",i)
                print("LIGNE/colonne ANCIEN MOT : ",ligneAncienMot,colonneAncienMot)
                print("LIGNE/COLONNE LETTRE ANCIEN MOT : ",ligneLettreAncienMot,colonneLettreAncienMot)
                ligneAncienMotR,colonneAncienMotR = bs.ajouterMot(l,i,pos,sens,indiceMot,motOpti,motOptiL,ligneLettreAncienMot,colonneLettreAncienMot,ligneAncienMot,colonneAncienMot)
                if (ligneAncienMotR==-1) : 
                    print("PAS CE MOT LA : ",motOptiL)
                    tabCond.append(motOptiL)
                    while ligneAncienMotR ==-1 and motOptiL :
                        #print("DANS LA BOUCLE")
                        motOptiL,pos = motoptiAvecLConditions(tirageRestant,l,tabCond)
                        #print("nouveau mot proposé : ",motOptiL) 
                        ligneAncienMotR,colonneAncienMotR = bs.ajouterMot(l,i,pos,sens,indiceMot,motOpti,motOptiL,ligneLettreAncienMot,colonneLettreAncienMot,ligneAncienMot,colonneAncienMot)
                        tabCond.append(motOptiL)
                    if ligneAncienMotR != -1 :
                        bs.affichage()
                        print("UN MOT A ETE TROUVE")
                        ligneAncienMot = ligneAncienMotR
                        colonneAncienMot = colonneAncienMotR
                        motTrouve = True
                    else :
                        print("PLUS DE MOT") ; return 0 ;

                else :
                    bs.affichage()
                    print("UN MOT A ETE TROUVE")
                    ligneAncienMot = ligneAncienMotR
                    colonneAncienMot = colonneAncienMotR
                    motTrouve = True
                print("FINITO : new ligne/colonne : ",ligneAncienMot,colonneAncienMot)
                print("INDICE MOT : ",indiceMot)
                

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