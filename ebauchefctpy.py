import random

with open('listemotsfr.txt', 'r', encoding='utf-8') as file:
    limots = [line.strip() for line in file]

lettres = ["a","a","a","a","a","a","a","a","a","b","b","c","c","d","d","d","e","e","e","e","e","e","e","e","e","e","e","e","e","e","e","f","f","g","g","h","h","i","i","i","i","i","i","i","i","j","k","l","l","l","l","l",
"m","m","m","n","n","n","n","n","n","o","o","o","o","o","o","p","p","q","r","r","r","r","r","r","s","s","s","s","s","s","t","t","t","t","t","t","u","u","u","u","u","u","v","v","x","y","z","z"]

def genealea():
    return lettres[random.randint(0, len(lettres))] 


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

a=[]
for i in range(5):
    a += genealea()
print(a)
print(motopti(a))