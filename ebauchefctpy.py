import random

with open('listemotfr.txt', 'r', encoding='utf-8') as file:
    limots = [line.strip() for line in file]

lettres = ["A","A","A","A","A","A","A","A","A","B","B","C","C","D","D","D","E","E","E","E","E","E","E","E","E","E","E","E","E",
"E","E","F","F","G","G","H","H","I","I","I","I","I","I","I","I","J","K","L","L","L","L","L","M","M","M","N","N","N","N","N","N",
"O","O","O","O","O","O","P","P","Q","R","R","R","R","R","R","S","S","S","S","S","S","T","T","T","T","T","T","U","U","U","U","U",
"U","V","V","X","Y","Z","Z"
]

def genealea():
    return lettres[random.randint(0, len(lettres))] 


def lettredansmot(l2,m):
    for v in m:
        if not (v in l2):
            return False
        else:
            i=0
            while i<(len(l2)):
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
for i in range(7):
    a += genealea()
print(a)

print(motopti(a))