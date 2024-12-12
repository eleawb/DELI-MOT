import random

with open('listemotfr.txt', 'r', encoding='utf-8') as file:
    limots = [line.strip() for line in file]

lettres = ["a","a","a","a","a","a","a","a","a","b","b","c","c","d","d","d","e","e","e","e","e","e","e","e","e","e","e","e","e","e","e","f","f","g","g","h","h","i","i","i","i","i","i","i","i","j","k","l","l","l","l","l",
"m","m","m","n","n","n","n","n","n","o","o","o","o","o","o","p","p","q","r","r","r","r","r","r","s","s","s","s","s","s","t","t","t","t","t","t","u","u","u","u","u","u","v","v","x","y","z","z"]

def genealea():
    return lettres[random.randint(0, len(lettres))] 


def genealeaconsonne():
    a = lettres[random.randint(0, len(lettres))] 
    while not (a in ["B", "C", "D", "F", "G", "H", "J", "K", "L", "M", "N", "P", "Q", "R", "S", "T", "V", "W", "X", "Z"]):
        a= lettres[random.randint(0, len(lettres))] 
    return a 

def genealeavoyelle():
    a = lettres[random.randint(0, len(lettres))] 
    while not (a in ["A", "E", "I", "O", "U","Y"]):
        a = lettres[random.randint(0, len(lettres))] 
    return a 

def tirernlettre(n):
    l = []
    for i in range(n):
        l+=genealea()
    return l

def lettredansmot(l2,m):
    for v in m:
        if not (v in l2):
            return False
        else:
            i=0
            while i<(len(l2)-1):
                if l2[i]==v:
                    del l2[i]
                    i=len(l2)
                else:
                    i+=1
    return True



def motopti(l):
    res=""
    i = 0
    while i<(len(limots)-1):
        if len(limots[i])>len(res) and len(limots[i])<=len(l):
            l2 = []
            for v in l:
                l2.append(v)
            if lettredansmot(l2,limots[i]):
                res=limots[i]
        i+=1
    return res



def ptsdansmots(m):
    pts=0
    for v in m:
        if v in ["A", "E", "I", "O", "U","Y"]:
            pts+=5
        else:
            pts+=3
    return pts

def motplusdepts(l):
    pts=0
    res=""
    i = 0
    while i<(len(limots)-1):
        if len(limots[i])<=len(l):
            l2 = []
            for v in l:
                l2.append(v)
            if lettredansmot(l2,limots[i]):
                a = ptsdansmots(limots[i])
                if a>pts:
                    res=limots[i]
                    pts=a
        i+=1
    return res



def motoptigagnant(l,ll):
    res = []
    mg=""
    njg=-1
    for i,m in enumerate(l):
        if not (lettredansmot(ll,m)) or not (m in limots):           #initialiser une liste [""] de longueur n joueurs
            l[i]=""                             #si le mot du joueur i n'est pas formé uniquement des lettres de tirées il est remplacé par ""
    for j in range(len(l)-1):
        if len(l[j])>len(mg):
            mg=l[j]
            njg=j
        """if len(l[j])==len(mg):
            mg=l[j]
            njg=j"""
    return res          #AAAAAAAAAAAAAAAAAAAAAAAA FIIIIIIIIIIIIIIIINNNNNNNNNNNNNNNNNNIIIIIIIIIIIIIIIIIIIRRRRRRRRRRRRRRRRRRR





a = tirernlettre(3)
print(a)

print("mot opti : ", motopti(a))
print("mot plus de pts", motplusdepts(a))
print(motoptigagnant(["HTAUSS", "BOULE", "BOULE", "BOULE"], ["C","H","A","U","S","S","E","T","T","E"]))


