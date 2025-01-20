import random
from fonctions_necessaires import *
import math



class BananaSolver :
    def __init__(self,optiMot):
        self.grille = [['.' for i in range(len(optiMot)+10)] for i in range (len(optiMot)+10)]
        self.largeur = len(optiMot)+5
        self.milieu = math.floor(self.largeur//2)
        self.grille[self.milieu] = ['.' for i in range(5)]+list(optiMot) +['.' for i in range(5)]
    #ici on creer la classe Banasolver qui represente la grille de jeux qui a pour dimension la longueur du mot 
    #qui lui est passe en parametre plus 10, on place ensuite au centre de cette grille ce mot



    def affichage(self):
        print("[")
        for i in range (self.largeur):
            print("\t");print(self.grille[i]) 
        print("]")
    #methode permettant l'affichage d'un objet bananaSolver (affichage de la grille)



    def encol(self, cl):
        for ligne in range(self.largeur):
            for col in range(self.largeur):     #parcours de la grille
                coordlettre=(ligne,col)         #enregistrement des coordonnees de la case parcourue a l'instant T

                if self.grille[ligne][col]!='.':      #si la case contient un '.' alors pas la peine de chercher de mot            
                                                      #car les mots doivent etre connexes et si demarre 
                    listemots=listemotposs(cl,self.grille[ligne][col])      #construit la liste de tuples formes mots possibles contenant 
                                                                            #obligatoirement la lettre trouvee et construit a partir des lettres restantes et de l'indice de la "lettre obligatoire"
                    listemots=sorted(listemots, key=lambda x: len(x[0]), reverse=True)  #trie de la liste dans l'ordre decroissant de la longueur des mots
                    
                    if len(listemots)>0:                                                #si il existe des mots possibles verifications de la possibilite de leur 
                                                                                        #placement dans la grille de jeu
                        for mot in listemots:
                            placementossible =True
                            
                            for i in range(len(mot[0])):                        #parcours de chaque lettre du mot pour verifier si le mot n'invalide pas la grille 
                                if ((coordlettre[0]+i)<len(self.grille[0]) and (coordlettre[0]-mot[1]+i)>=0):   #verifie si le mot rentre bien dans la grille
                                    
                                    if i<mot[1] and (coordlettre[0]-mot[1]+i)==0:                               #cas ou la lettre est en amont de la lettre permettant la connexitee et ou le mot 
                                                                                                                #demarre a partir d'un bord superieur du tableau
                                        
                                        if not(self.grille[coordlettre[0]-mot[1]+i][coordlettre[1]]=='.' 
                                        and self.grille[coordlettre[0]-mot[1]+i][coordlettre[1]+1]=='.'         #teste si la case de l'emplacement de la lettre est libre et les cases a sa droite et sa gauche sont libres
                                        and self.grille[coordlettre[0]-mot[1]+i][coordlettre[1]-1]=='.'):
                                            
                                            placementossible=False

                                    elif i<mot[1]:                                                              #cas ou la lettre est en amont de la lettre permettant la connexitee

                                        if not(self.grille[coordlettre[0]-mot[1]+i][coordlettre[1]]=='.' 
                                        and self.grille[coordlettre[0]-mot[1]-1][coordlettre[1]]=='.'           #teste si la case de l'emplacement de la lettre est libre et les cases a sa droite et sa gauche sont libres
                                        and self.grille[coordlettre[0]-mot[1]+i][coordlettre[1]+1]=='.'         # ainsi que la case au dessus de l'emplacement de la lettre
                                        and self.grille[coordlettre[0]-mot[1]+i][coordlettre[1]-1]=='.'):
                                            
                                            placementossible=False

                                    elif i>mot[1] and (coordlettre[0]-mot[1]+i)==len(self.grille[0])-1:         #cas ou la lettre est en aval de la lettre permettant la connexitee et ou le mot 
                                                                                                                #fini au bord inferieur du tableau

                                        if not(
                                            (self.grille[coordlettre[0]+i-mot[1]][coordlettre[1]]=='.'   
                                            and self.grille[coordlettre[0]+i-mot[1]][coordlettre[1]+1]=='.'     #teste si l'emplacement est libre et si la case au dessus, a droite, et a gauche sont libres
                                            and self.grille[(coordlettre[0]+i-mot[1])][(coordlettre[1]-1)]=='.'
                                            )):
                                            
                                            placementossible=False

                                    elif i>mot[1]:                                                              #cas ou la lettre est en aval de la lettre permettant la connexitee
                                        if not(
                                            (self.grille[coordlettre[0]+i-mot[1]][coordlettre[1]]=='.' 
                                            and self.grille[coordlettre[0]+i-mot[1]+1][coordlettre[1]]=='.'     #teste si l'emplacement est libre et si la case au dessus, en dessous, a droite, et a gauche sont libres
                                            and self.grille[coordlettre[0]+i-mot[1]][coordlettre[1]+1]=='.' 
                                            and self.grille[(coordlettre[0]+i-mot[1])][(coordlettre[1]-1)]=='.'
                                            )):
                                            
                                          placementossible=False

                                    elif i==mot[1] and (coordlettre[0]-mot[1]+i) == len(self.grille[0])-1:      #cas ou la lettre est la lettre permettant la connexitee et se trouve au bord inferieur de la grille
                                        
                                        if not(self.grille[coordlettre[0]-1][coordlettre[1]]=='.'               #teste si la case au dessus est libre                  
                                        ):
                                            
                                            placementossible=False

                                    elif i==mot[1] and (coordlettre[0]-mot[1]+i)==0:                            #cas ou la lettre est la lettre permettant la connexitee et se trouve au bord superieur de la grille

                                        if not(self.grille[coordlettre[0]+1][coordlettre[1]]=='.'               #teste si la case d'en dessous est disponible     
                                        ):
                                            
                                            placementossible=False

                                    else:                                                                       #cas ou la lettre est la lettre permettant la connexitee

                                        if not(self.grille[coordlettre[0]-1][coordlettre[1]]=='.'
                                               and self.grille[coordlettre[0]+1][coordlettre[1]]=='.'           #teste si les cases au dessus et en dessous sont disponibles
                                        ):
                                            
                                            placementossible=False

                                else:
                                    placementossible=False

                            if placementossible:                                    #si le placement est possible       

                                for l in range(len(mot[0])):
                                    if l<mot[1]:
                                        self.grille[coordlettre[0]-mot[1]+l][coordlettre[1]]=mot[0][l]      #placement des lettre en amont de la lettre permettant la connexitee
                                    elif l>mot[1]:
                                        self.grille[coordlettre[0]+l-mot[1]][coordlettre[1]]=mot[0][l]      #placement des lettre en aval de la lettre permettant la connexitee
                                    elif l==mot[1]:                                                         #si la lettre est la lettre permettant la connexite on ne fait rien
                                        pass
                                
                                return mot[0]           #retourne le mot choisi et place par la methode
    #methode permettant de placer en colonne un mot respectant certaines conditions qui sont: la connexitee avec un mot
    #deja present, utilisant seulement les lettres passees en parametre, et n'invalidant pas la grille


    def enligne(self, cl):
        for col in range(self.largeur):
            for ligne in range(self.largeur):
                coordlettre=(ligne,col)

                if self.grille[ligne][col]!='.':
                    
                    listemots=listemotposs(cl,self.grille[ligne][col])
                    listemots=sorted(listemots, key=lambda x: len(x[0]), reverse=True)                   

                    if len(listemots)>0:
                        for mot in listemots:
                            placementossible =True
                            
                            for i in range(len(mot[0])):
        
                                if ((coordlettre[1]+i+1)<len(self.grille[0]) and (coordlettre[1]-mot[1]+i)>=0):    
                                    
                                    if i<mot[1] and (coordlettre[1]-mot[1]+i)==0:
                                        
                                        if not(self.grille[coordlettre[0]][coordlettre[1]-mot[1]+i]=='.'  
                                        and self.grille[coordlettre[0]+1][coordlettre[1]-mot[1]+i]=='.' 
                                        and self.grille[coordlettre[0]-1][coordlettre[1]-mot[1]+i]=='.'):
                                            
                                            placementossible=False
                                               
                                    elif i<mot[1]:
                                        
                                        if not(self.grille[coordlettre[0]][coordlettre[1]-mot[1]+i]=='.' 
                                        and self.grille[coordlettre[0]][coordlettre[1]-mot[1]-1]=='.' 
                                        and self.grille[coordlettre[0]+1][coordlettre[1]-mot[1]+i]=='.' 
                                        and self.grille[coordlettre[0]-1][coordlettre[1]-mot[1]+i]=='.'):
                                        
                                            placementossible=False

                                    elif i>mot[1] and (coordlettre[1]-mot[1]+i)==len(self.grille[0])-1:
                                        
                                        if not(
                                        (self.grille[coordlettre[0]][coordlettre[1]+i-mot[1]]=='.' 
                                        and self.grille[coordlettre[0]+1][coordlettre[1]+i-mot[1]]=='.' 
                                        and self.grille[(coordlettre[0]-1)][(coordlettre[1]+i-mot[1])]=='.'
                                        )):
                                            
                                            placementossible=False


                                    elif i>mot[1]:


                                        if not(
                                        (self.grille[coordlettre[0]][coordlettre[1]+i-mot[1]]=='.' 
                                        and self.grille[coordlettre[0]][coordlettre[1]+i-mot[1]+1]=='.'
                                        and self.grille[coordlettre[0]+1][coordlettre[1]+i-mot[1]]=='.' 
                                        and self.grille[(coordlettre[0]-1)][(coordlettre[1]+i-mot[1])]=='.'
                                        )):
                                        
                                        
                                            placementossible=False

                                    else:

                                        if not(self.grille[coordlettre[0]][coordlettre[1]+1]=='.' 
                                        and self.grille[coordlettre[0]][coordlettre[1]-1]=='.'
                                        and self.grille[coordlettre[0]][coordlettre[1]+i+1]=='.'
                                        ):
                                            
                                            placementossible=False
                                    

                                elif i==mot[1] and (coordlettre[1]-mot[1]+i) == len(self.grille[0])-1:
                                        
                                        if not(self.grille[coordlettre[0]][coordlettre[1]-1]=='.'                                       
                                        ):
                                            
                                            placementossible=False

                                elif i==mot[1] and (coordlettre[1]-mot[1]+i)==0:

                                    if not(self.grille[coordlettre[0]][coordlettre[1]+1]=='.'                          
                                    ):
                                        
                                        placementossible=False

                                else:

                                    if not(self.grille[coordlettre[0]][coordlettre[1]-1]=='.'
                                            and self.grille[coordlettre[0]][coordlettre[1]+1]=='.'
                                    ):
                                        
                                        placementossible=False

                            if placementossible:

                                for l in range(len(mot[0])):
                                    if l<mot[1]:
                                        self.grille[coordlettre[0]][coordlettre[1]+l-mot[1]]=mot[0][l]
                                    elif l>mot[1]:
                                        self.grille[coordlettre[0]][coordlettre[1]-mot[1]+l]=mot[0][l]
                                    elif l==mot[1]:
                                        pass
                                
                                return mot[0]
    #methode permettant de placer en colonne un mot respectant certaines conditions qui sont: la connexitee avec un mot
    #deja present, utilisant seulement les lettres passees en parametre, et n'invalidant pas la grille
    #meme principe de fonctionnement que la methode encol() mais a en ligne()
                        



def listemotposs(cl,lsup):
    cl=cl+lsup
    res=[]
    i = 0
    while i<(len(limots)):
        copiel=list(cl)
        if lettredansmot(copiel,limots[i]) and lsup in limots[i]:
            for l in range(len(limots[i])):
                if limots[i][l] == lsup:
                    pl = l
            res.append((limots[i].upper(),pl))
        i+=1
    return res
#retourne une liste de tuple contenant un mot realisable avec des lettres contenues dans cl et contenant la lettre lsup et 
#l'indice de la lettre lsup dans ce mot




                                        

def resoudre(ll):
    ll=ll.upper()       #met la chaine en majuscule
    print("liste lettres : " + ll)   
    optimot = motopti(ll)           #optimot est le mot optimal pouvant etre creer avec les lettres contenues dans ll
    bs=BananaSolver(optimot)        #creation de l'objet 
    
    for l in optimot:
        ll=ll.replace(l ,"", 1)         #supressions dans ll des lettres utilisees
    bs.affichage()
    print("mot choisi : " + optimot)
    print("liste lettres restantes : " + ll)
    
    i=0

    while len(ll)>0:            #essaye de vider ll tant que possible en alternant l'utilisation de encol() et enligne() pour une meilleure efficacite
        if i%2==0: 
            mot=bs.encol(ll)    
            if mot!=None:       
                bs.affichage()
                for l in mot:
                    ll=ll.replace(l , "", 1)           #si aucun mot trouve par encol() on essaye avec enligne()
                print("mot choisi : " + mot)                
                print("liste lettres restantes : " + ll)

            else:
                    mot=bs.enligne(ll)
                    if mot!=None:
                        bs.affichage()
                        for l in mot:
                            ll=ll.replace(l , "", 1)
                        print("mot choisi : " + mot)
                        print("liste lettres restantes : " + ll)

                    else:   
                        bs.affichage()         
                        print("aucun mot trouvé fin :(")
                        return
                
        else:
            mot = bs.enligne(ll)
            if mot!=None:
                bs.affichage()
                for l in mot:
                    ll=ll.replace(l , "", 1)        
                print("mot choisi : " + mot)                
                print("liste lettres restantes : " + ll)

            else:
                mot = bs.encol(ll)
                bs.affichage()
                if mot!=None:                               #si aucun mot trouve par enligne() on essaye avec encol()
                        bs.affichage()
                        for l in mot:
                            ll=ll.replace(l , "", 1)
                        print("mot choisi : " + mot)
                        print("liste lettres restantes : " + ll)

                else:   
                    bs.affichage()         
                    print("aucun mot trouvé fin :(")
                    return
        i+=1    
    print("FIN! :)")
    return 


tirage=tirernlettre(24) # on genere une liste de n lettres

res=""
for l in tirage:        # on change cette liste en chaine de caracteres
    res+=l


resoudre(res)           # on passe cette chaine en parametree du solver




