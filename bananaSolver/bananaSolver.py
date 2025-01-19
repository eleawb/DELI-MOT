import random
from fonctions_necessaires import *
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

                if self.grille[ligne][col]!='.':                    

                    listemots=listemotposs(cl,self.grille[ligne][col])
                    listemots=sorted(listemots, key=lambda x: len(x[0]), reverse=True)
                    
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

                                        if not(self.grille[coordlettre[0]-mot[1]+i][coordlettre[1]]=='.' 
                                        and self.grille[coordlettre[0]-mot[1]-1][coordlettre[1]]=='.'
                                        and self.grille[coordlettre[0]-mot[1]+i][coordlettre[1]+1]=='.' 
                                        and self.grille[coordlettre[0]-mot[1]+i][coordlettre[1]-1]=='.'):
                                            
                                            placementossible=False

                                    elif i>mot[1] and (coordlettre[0]-mot[1]+i)==len(self.grille[0])-1:

                                        if not(
                                            (self.grille[coordlettre[0]+i-mot[1]][coordlettre[1]]=='.' 
                                               
                                            and self.grille[coordlettre[0]+i-mot[1]][coordlettre[1]+1]=='.' 
                                            and self.grille[(coordlettre[0]+i-mot[1])][(coordlettre[1]-1)]=='.'
                                            )):
                                            
                                            placementossible=False

                                    elif i>mot[1]:
                                        if not(
                                            (self.grille[coordlettre[0]+i-mot[1]][coordlettre[1]]=='.' 
                                            and self.grille[coordlettre[0]+i-mot[1]+1][coordlettre[1]]=='.'   
                                            and self.grille[coordlettre[0]+i-mot[1]][coordlettre[1]+1]=='.' 
                                            and self.grille[(coordlettre[0]+i-mot[1])][(coordlettre[1]-1)]=='.'
                                            )):
                                            
                                          placementossible=False

                                    else:
                                        
                                        if not(self.grille[coordlettre[0]+1][coordlettre[1]]=='.' 
                                        and self.grille[coordlettre[0]-1][coordlettre[1]]=='.'
                                        and self.grille[coordlettre[0]+i+1][coordlettre[1]]=='.'
                                        ):
                                            
                                            placementossible=False

                                       
                                else:
                                    placementossible=False

                            if placementossible:                        

                                for l in range(len(mot[0])):
                                    if l<mot[1]:
                                        self.grille[coordlettre[0]-mot[1]+l][coordlettre[1]]=mot[0][l]
                                    elif l>mot[1]:
                                        self.grille[coordlettre[0]+l-mot[1]][coordlettre[1]]=mot[0][l]
                                    elif l==mot[1]: 
                                        pass
                                
                                return mot[0]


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
                                        and self.grille[coordlettre[0]][coordlettre[1]-mot[1]+i-1]=='.' 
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
                                    

                                else:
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


tirage=tirernlettre(24)
res=""
for l in tirage:
    res+=l
print(res)
resoudre(res)




