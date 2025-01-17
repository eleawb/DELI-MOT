import random
from fonctionsmotlepluslong import *
import math



class BananaSolver :
    def __init__(self,optiMot):
        self.grille = [['.' for i in range(len(optiMot)+10)] for i in range (len(optiMot)+10)]
        self.largeur = len(optiMot)+5
        self.milieu = math.floor(self.largeur//2)
        self.grille[self.milieu] = ['.' for i in range(5)]+list(optiMot) +['.' for i in range(5)]

    def affichage(self):
        print("[")
        for i in range (self.largeur):
            print("\t");print(self.grille[i]) 
        print("]")



    def encol(self, cl):
        for ligne in range(self.largeur):
            for col in range(self.largeur):
                coordlettre=(ligne,col)

                #print(coordlettre)

                if self.grille[ligne][col]!='.':

                    #print("diferent de '.'")

                    listemots=listemotposs(cl,self.grille[ligne][col])
                    listemots=sorted(listemots, key=lambda x: len(x[0]), reverse=True)
                    #print(listemots)

                    if len(listemots)>0:
                        for mot in listemots:
                            placementossible =True
                            
                            for i in range(len(mot[0])):
                                if ((coordlettre[0]+i)<len(self.grille[0]) and (coordlettre[0]-mot[1]+i)>=0):
                                    
                                    if i<mot[1] and (coordlettre[0]-mot[1]+i)==0:
                                        if not(self.grille[coordlettre[0]-mot[1]+i][coordlettre[1]]=='.' 
                            
                                        and self.grille[coordlettre[0]-mot[1]+i][coordlettre[1]+1]=='.' 
                                        and self.grille[coordlettre[0]-mot[1]+i][coordlettre[1]-1]=='.'):
                                            
                                            placementossible=False


                                    elif i<mot[1]:

                                        #print("i<mot[0]")

                                        if not(self.grille[coordlettre[0]-mot[1]+i][coordlettre[1]]=='.' 
                                        and self.grille[coordlettre[0]-mot[1]-1][coordlettre[1]]=='.'
                                        and self.grille[coordlettre[0]-mot[1]+i][coordlettre[1]+1]=='.' 
                                        and self.grille[coordlettre[0]-mot[1]+i][coordlettre[1]-1]=='.'):
                                            
                                        #    print(self.grille[coordlettre[1]-i][coordlettre[0]])
                                            #print(mot[0])
                                            #print(self.grille[coordlettre[0]-i-1][coordlettre[1]])
                                        #    print(self.grille[coordlettre[1]-i][coordlettre[0]+1])
                                        #    print(self.grille[coordlettre[1]-i][coordlettre[0]-1])



                                        #   print("place impossible 1")

                                            placementossible=False


                                    elif i>mot[1] and (coordlettre[0]-mot[1]+i)==len(self.grille[0])-1:

                                        if not(
                                            (self.grille[coordlettre[0]+i-mot[1]][coordlettre[1]]=='.' 
                                               
                                            and self.grille[coordlettre[0]+i-mot[1]][coordlettre[1]+1]=='.' 
                                            and self.grille[(coordlettre[0]+i-mot[1])][(coordlettre[1]-1)]=='.'
                                            )):
                                            #print(coordlettre)
                                            #print(self.grille[coordlettre[1]+i][coordlettre[0]])
                                            #print(self.grille[coordlettre[1]+i+1][coordlettre[0]])
                                            #print(self.grille[coordlettre[1]+i][coordlettre[0]+1])
                                            #print(self.grille[coordlettre[1]+i][coordlettre[0]-1])
                                            #print("place impossible 2")
                                            
                                            placementossible=False




                                    elif i>mot[1]:
                                        if not(
                                            (self.grille[coordlettre[0]+i-mot[1]][coordlettre[1]]=='.' 
                                            and self.grille[coordlettre[0]+i-mot[1]+1][coordlettre[1]]=='.'   
                                            and self.grille[coordlettre[0]+i-mot[1]][coordlettre[1]+1]=='.' 
                                            and self.grille[(coordlettre[0]+i-mot[1])][(coordlettre[1]-1)]=='.'
                                            )):
                                            #print(coordlettre)
                                            #print(self.grille[coordlettre[0]+i-mot[1]][coordlettre[1]])
                                            #print(self.grille[coordlettre[0]+i-mot[1]+1][coordlettre[1]])
                                            #print(self.grille[coordlettre[0]+i-mot[1]][coordlettre[1]+1])
                                            #print(self.grille[(coordlettre[0]+i-mot[1])][(coordlettre[1]-1)])
                                            #print("place impossible 2")
                                            
                                            placementossible=False
                                    else:
                                        #print("le else")
                                        
                                        if not(self.grille[coordlettre[0]+1][coordlettre[1]]=='.' 
                                        and self.grille[coordlettre[0]-1][coordlettre[1]]=='.'
                                        and self.grille[coordlettre[0]+i+1][coordlettre[1]]=='.'
                                        ):
                                            #print(coordlettre)
                                            #print("place impossible 3")
                                            
                                            placementossible=False

                                        #print("le else")

                                else:
                                    placementossible=False

                            if placementossible:

                                #print("placement possible")

                                for l in range(len(mot[0])):
                                    if l<mot[1]:
                                        self.grille[coordlettre[0]-mot[1]+l][coordlettre[1]]=mot[0][l]
                                    elif l>mot[1]:
                                        self.grille[coordlettre[0]+l-mot[1]][coordlettre[1]]=mot[0][l]
                                    elif l==mot[1]: 
                                        pass
                                print(mot[0])
                                return mot[0]


    def enligne(self, cl):
        for col in range(self.largeur):
            for ligne in range(self.largeur):
                coordlettre=(ligne,col)

                #print(coordlettre)

                if self.grille[ligne][col]!='.':

                    #print("diferent de '.'")

                    #print(self.grille[ligne][col])
                    listemots=listemotposs(cl,self.grille[ligne][col])
                    listemots=sorted(listemots, key=lambda x: len(x[0]), reverse=True)
                    #print(listemots)

                    if len(listemots)>0:
                        for mot in listemots:
                            placementossible =True
                            
                            for i in range(len(mot[0])):
        
                                if ((coordlettre[1]+i+1)<len(self.grille[0]) and (coordlettre[1]-mot[1]+i)>=0):    
                                    
                                    if i<mot[1] and (coordlettre[1]-mot[1]+i)==0:
                                        #print("je rentre dans le 1 ")
                                        if not(self.grille[coordlettre[0]][coordlettre[1]-mot[1]+i]=='.'  
                                        and self.grille[coordlettre[0]+1][coordlettre[1]-mot[1]+i]=='.' 
                                        and self.grille[coordlettre[0]-1][coordlettre[1]-mot[1]+i]=='.'):
                                            
                                            placementossible=False
                                        
                                    
                                    elif i<mot[1]:
                                        #print("je rentre dans le 2 ")
                                        #print(mot[1])

                                        if not(self.grille[coordlettre[0]][coordlettre[1]-mot[1]+i]=='.' 
                                        and self.grille[coordlettre[0]][coordlettre[1]-mot[1]+i-1]=='.' 
                                        and self.grille[coordlettre[0]+1][coordlettre[1]-mot[1]+i]=='.' 
                                        and self.grille[coordlettre[0]-1][coordlettre[1]-mot[1]+i]=='.'):
                                            
                                            #print(self.grille[coordlettre[0]-i][coordlettre[1]])
                                            #print(self.grille[coordlettre[0]-i-1][coordlettre[1]])
                                            #print(self.grille[coordlettre[0]-i][coordlettre[1]+1])
                                            #print(self.grille[coordlettre[0]-i][coordlettre[1]-1])



                                            #print("place impossible 1")

                                            placementossible=False


                                    elif i>mot[1] and (coordlettre[1]-mot[1]+i)==len(self.grille[0])-1:
                                        
                                        if not(
                                        (self.grille[coordlettre[0]][coordlettre[1]+i-mot[1]]=='.' 
                                        and self.grille[coordlettre[0]+1][coordlettre[1]+i-mot[1]]=='.' 
                                        and self.grille[(coordlettre[0]-1)][(coordlettre[1]+i-mot[1])]=='.'
                                        )):
                                        
                                            #print(self.grille[coordlettre[0]][coordlettre[1]+i])
                                            #print(self.grille[coordlettre[0]][coordlettre[1]+i+1])
                                            #print(self.grille[coordlettre[0]+1][coordlettre[1]+i])
                                            #print(self.grille[coordlettre[0]-1][coordlettre[1]+i])
                                            #print("place impossible 2")
                                            
                                            placementossible=False



                                    elif i>mot[1]:

                                        #print(mot[0])
                                        #print("i>mot[1]")
                                        

                                        if not(
                                        (self.grille[coordlettre[0]][coordlettre[1]+i-mot[1]]=='.' 
                                        and self.grille[coordlettre[0]][coordlettre[1]+i-mot[1]+1]=='.'
                                        and self.grille[coordlettre[0]+1][coordlettre[1]+i-mot[1]]=='.' 
                                        and self.grille[(coordlettre[0]-1)][(coordlettre[1]+i-mot[1])]=='.'
                                        )):
                                        
                                            #print(self.grille[coordlettre[0]][coordlettre[1]+i-mot[1]])
                                            #print(self.grille[coordlettre[0]][coordlettre[1]+i-mot[1]+1])
                                            #print(self.grille[coordlettre[0]+1][coordlettre[1]+i-mot[1]])
                                            #print(self.grille[(coordlettre[0]-1)][(coordlettre[1]+i-mot[1])])
                                            #print("place impossible 2")
                                            
                                            placementossible=False
                                    else:

                                        #print("le else")
                                        #print(self.grille[coordlettre[0]][coordlettre[1]+1])

                                        if not(self.grille[coordlettre[0]][coordlettre[1]+1]=='.' 
                                        and self.grille[coordlettre[0]][coordlettre[1]-1]=='.'
                                        and self.grille[coordlettre[0]][coordlettre[1]+i+1]=='.'
                                        ):
                                            
                                            
                                        
                                            #print("place impossible 3")
                                            
                                            placementossible=False
                                    
                                else:
                                    placementossible=False

                            if placementossible:

                                #print("placement possible")

                                for l in range(len(mot[0])):
                                    if l<mot[1]:
                                        self.grille[coordlettre[0]][coordlettre[1]+l-mot[1]]=mot[0][l]
                                    elif l>mot[1]:
                                        self.grille[coordlettre[0]][coordlettre[1]-mot[1]+l]=mot[0][l]
                                    elif l==mot[1]:
                                        pass
                                print(mot[0])
                                return mot[0]

                        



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


"""
def listemotposs(cl, lsup):
    # Convertir cl en set pour des recherches plus rapides
    cl_set = set(cl)
    
    res = []
    for mot in limots:
        if lettredansmot(cl_set, mot) and lsup in mot:
            # Trouver l'indice de lsup dans mot
            pl = mot.index(lsup)
            # Ajouter le mot en majuscule et l'indice de lsup
            res.append((mot.upper(), pl))
    
    return res
"""



                                        

def resoudre(ll):
    ll=ll.upper()
    optimot = motopti(ll)
    bs=BananaSolver(optimot)
    for l in optimot:
        ll=ll.replace(l ,"", 1)
    bs.affichage()
    i=0
    while len(ll)>0:
        
        if i%2==0: 
            mot=bs.encol(ll)
            if mot==None:
                mot2 = bs.enligne(ll)
                print("en ligne pcq pas de sol en colonne " )
                bs.affichage()
                for l in mot2:
                    ll=ll.replace(l , "", 1)
                print(ll)

            else:   
                bs.affichage()         
                for l in mot:
                    ll=ll.replace(l , "", 1)
                print(ll)
        else:
            mot = bs.enligne(ll)
            if mot!=None:
                bs.affichage()
                for l in mot:
                    ll=ll.replace(l , "", 1)
                print(ll)
            else:
                mot2 = bs.encol(ll)
                print("en col pcq pas de sol en ligne " )
                bs.affichage()
                for l in mot2:
                    ll=ll.replace(l , "", 1)
                print(ll)
        i+=1
        print(i)    
    print("FIN!")
    return 


tirage=tirernlettre(144)
res=""
for l in tirage:
    res+=l
print(res)
resoudre(res)


"""
print(listemotposs("ABCDEFGH","Y"))
optim=motopti("AGEHRJTLDNJEJEUUEN")
bs = BananaSolver(optim)
bs.affichage()
bs.encol("IE")
bs.affichage()
bs.enligne("VJDBNSDIKFJZK ")
bs.affichage()
bs.encol("KJNFBKJNDF")
bs.affichage()
bs.enligne("KDGHBER")
bs.affichage()
bs.encol("LEMOP")
bs.affichage()
bs.enligne("AZER")
bs.affichage()
bs.encol("RI")
bs.affichage()
bs.enligne("EE")
bs.affichage()
"""

