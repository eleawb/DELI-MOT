from flask import Flask, render_template, jsonify, request
from flask_socketio import SocketIO, emit
import random

app = Flask(__name__)
socketio = SocketIO(app)

#client texte

#client graphique

nb_courant_joueurs = 0

noms_joueurs = []
nb_joueurs = 2   # (la je mets 2 pour les tests car c'est embettant sinon) Nombre maximum de joueurs


@app.route('/')
def connexion():
    return render_template('index.html')

@app.route('/connection')
def connexion2():
    return render_template('connection.html')

@app.route('/connection2')
def connection2():
    return render_template('connection2.html')

@app.route('/jeu')
def jeu():
    return render_template('jeu.html')

@app.route('/jeu2/<variable>')
def jeu2(variable):
    return render_template('jeu2.html')

# Partie pour gérer le jeu
with open('listemotfr.txt', 'r', encoding='utf-8') as file:
    limots = [line.strip() for line in file]

def motdansledico(m):
    return m in limots

def optimot_tableaudet_correct(tt):
    copiett = list(tt)
    for t in copiett:
        if len(t)!=1:               #si le tableau est de constitue d'une seul lettre alors c'est une des lettre tiree par le jeu donc on n'analyse pas
            mot=""
            for l in t:
                mot+=l
            if not(motdansledico(mot)):     #on verifie si le mot formé par les lettres de t est juste
                return False
    return True


# Liste des lettres, occurrence de chaque lettre en fonction de leur probabilité d'être tirée
lettres = ["A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "B", "B", "C", "C", "D", "D", "D", "E", "E", "E", "E", "E",
        "E", "E", "E", "E", "E", "E", "E", "E", "E", "E", "E", "E", "E", "E", "E", "F", "F", "G", "G", "H", "H", "I", "I", "I", "I",
        "I", "I", "I", "I", "J", "K", "L", "L", "L", "L", "L", "M", "M", "M", "N", "N", "N", "N", "N", "O", "O", "O", "O", "O",
        "P", "P", "Q", "R", "R", "R", "R", "S", "S", "S", "S", "S", "S", "T", "T", "T", "T", "T", "U", "U", "U", "U", "U", "V",
        "V", "X", "Y", "Z", "Z"]

lettresPourOptiMot = ["A", "A", "A", "A", "A", "B", "C", "C", "D", "D", "E", "E", "E", "E", "E",
        "E", "E", "E", "E", "F", "F", "G", "H", "I", "I", "I", "I",
        "I", "J", "K", "L", "L", "L", "M", "M", "M", "N", "N", "N", "O", "O", "O",
        "P", "P", "Q", "R", "R", "R", "S", "S", "S", "S", "T", "T", "T", "U", "U", "U", "V",
        "V", "W" ,"X", "Y", "Z"]


def genealea():
    return lettres[random.randint(0, len(lettres)-1)] 

# Fonction permettant de tirer une liste de n lettres aléatoires
def tirernlettre(n):
    l = []
    for i in range(n):
        l += genealea()
    return l

def enleverNLettres(tab,n):
    lSup = []
    for i in range(n):
        lSup.append(tab.pop(0))
    return lSup


    return lSup

#AJOUT DE YASIR
lettresPourOptiMot = tirernlettre(64) #le deck
lettres_motOpti = enleverNLettres(lettresPourOptiMot,5)




# Ici nous obtenons une liste de 8 lettres aléatoires
lettres_globales = tirernlettre(8)

@app.route('/lettresOptiM')
def moptiMot():
    return jsonify({"letters" : lettres_motOpti, "reste" : lettresPourOptiMot})

@app.route('/letters', methods=['GET'])
def get_letters():
    return jsonify({"letters": lettres_globales})

mots_joueurs = []

@app.route('/submitWord', methods=['POST'])
def submit_word():
    mot = request.json.get('word')
    nom_joueur = request.json.get('nom_joueur')
    # Vérification de l'existence du mot dans le dictionnaire
    with open('listemotfr.txt', 'r', encoding='utf-8') as file:
        mots = file.read().splitlines()
        if mot not in mots:
            print(f"Mot '{mot}' non trouvé dans le dictionnaire.")
            return jsonify({"error": f"Attention, {mot} n'est pas dans le dictionnaire."}), 400
        else:
            print(f"Mot reçu : {mot}")
            mots_joueurs.append(mot)
            print(f"Liste des mots : {mots_joueurs}")
            
            # Émettre un événement pour informer tous les clients que la liste a changé
            socketio.emit('wordSubmitted', {'mots_joueurs': mots_joueurs})
            
            return jsonify({"message": "Mot reçu avec succès"}), 200

@app.route('/getWords', methods=['GET'])
def get_words():
    return jsonify({"mots_joueurs": mots_joueurs}), 200

@app.route('/motOpti', methods=['GET'])
def motopti():
    res = ""
    i = 0
    while i < (len(limots) - 1):
        if len(limots[i]) > len(res) and len(limots[i]) <= len(lettres_globales):
            l2 = []
            for v in lettres_globales:
                l2.append(v)
            if lettredansmot(l2, limots[i]):
                res = limots[i]
        i += 1    
    return jsonify({"motOpti": res})

def lettredansmot(lettres_globales, m):
    for v in m:
        if not (v in lettres_globales):
            return False
        else:
            i = 0
            while i < (len(lettres_globales)):
                if lettres_globales[i] == v:
                    del lettres_globales[i]
                    i = len(lettres_globales)
                else:
                    i += 1
    return True

# Partie pour gérer la page de connexion
@socketio.on('connect')
def handle_connect():
    # Envoie la liste actuelle des joueurs au nouveau client
    emit('majJoueurs', [{'nom': nom, 'numJoueur': i + 1} for i, nom in enumerate(noms_joueurs)])
    emit('letters', {"letters": lettres_globales})

@socketio.on('entree')
def handle_entree(nom_joueur):
    if len(noms_joueurs) < nb_joueurs:

        if nom_joueur not in noms_joueurs:
            noms_joueurs.append(nom_joueur)

            num_joueur = len(noms_joueurs)  # Le numéro du joueur commence à 1
            emit("numeroAuJoueur",num_joueur)


            # Prévenir les autres joueurs
            if len(noms_joueurs) > 1:
                emit('entreeAutreJoueur', {'nomJoueur': nom_joueur, 'nomsJoueurs': noms_joueurs}, broadcast=True)

            # Si le nombre maximum de joueurs est atteint
            if len(noms_joueurs) == nb_joueurs:
                emit('partiePrête', broadcast=True)
            
            # Affichage dans le terminal
            print(f"{nom_joueur} est entré(e) dans la partie")

            # Mise à jour de l'affichage des statuts
            emit('majJoueurs', [{'nom': nom, 'numJoueur': i + 1} for i, nom in enumerate(noms_joueurs)], broadcast=True)
        else:
            emit('nomDejaUtilisé', {'message': "Ce nom est déjà utilisé."})
    else:
        emit('partiePleine', {'message': "La partie est déjà pleine. Vous ne pouvez pas entrer."})

"""
@socketio.on('rejouer')
def handle_rejouer():
    # Réinitialiser les données de la partie pour tous les joueurs
    global lettres_globales, mots_joueurs, noms_joueurs
    
    # Réinitialisation des variables du jeu
    lettres_globales = tirernlettre(8)  # Générer de nouvelles lettres
    mots_joueurs = []  # Réinitialiser les mots des joueurs
    noms_joueurs = []  # Réinitialiser la liste des joueurs

    # Envoyer un message à tous les clients pour réinitialiser le jeu
    socketio.emit('reinitialiserJeu', {'message': 'La partie redémarre. Préparez-vous !'}, broadcast=True)
"""

@socketio.on("PARTIETERMINEE")
def partieTERMINEE():
    socketio.emit("terminus")


@socketio.on('disconnect')
def handle_disconnect():
    nom_joueur = request.sid  # Utilise l'identifiant de la session Socket.IO comme nom du joueur
    if nom_joueur in noms_joueurs:
        noms_joueurs.remove(nom_joueur)

        # Mise à jour des numéros de joueurs pour ceux qui restent
        emit('majJoueurs', [{'nom': nom, 'numJoueur': i + 1} for i, nom in enumerate(noms_joueurs)], broadcast=True)

        # Prévenir tous les joueurs que quelqu'un a quitté
        emit('sortieJoueur', {'nomJoueur': nom_joueur, 'nomsJoueurs': noms_joueurs}, broadcast=True)



@socketio.on("pioche")
def joueurPioche(numJoueur):
    global lettresPourOptiMot
    lettreP = lettresPourOptiMot.pop(-1)
    emit("lettrePioche",{'lettreP' : lettreP })
    calculNum = (numJoueur%nb_joueurs)+1
    socketio.emit("affTour",calculNum)

@socketio.on("validerMot")
def validerMot(data):
    print("Voici data : ",data)
    print("Je suis entrain de valider un mot : ",data["mot"])
    global cpt
    if motdansledico(data['mot']):
        emit('motValide',data['mot']) #On doit mettre toutes les lettres en still (qu'on ne puisse pas les bouger)
        print("StatutCoupsFils : ",data['statutCoupFils'])
        emit("montreMot",{'mot':data['mot'],'statutCoupFils':data['statutCoupFils'], 'indexZone' : data['indexZone']}, broadcast=True)
        socketio.emit("affTour",(data['numJoueur']%nb_joueurs)+1)
        #donc tour d'un autre gars

    else :
        emit('motPasValide',data['mot'])
    
@socketio.on("TourInnit")
def tourInnit():
    emit("affTour",1)







#BANANA SOLITAIRE



lettresB = [
    *['A' for i in range(14)],  
    *['B' for i in range(3)],  
    *['C' for i in range(4)],  
    *['D' for i in range(4)],
    *['E' for i in range(21)], 
    *['F' for i in range(3)],  
    *['G' for i in range(2)],  
    *['H' for i in range(2)],  
    *['I' for i in range(12)], 
    'J',  
    'K',  
    *['L' for i in range(7)],  
    *['M' for i in range(4)],  
    *['N' for i in range(9)],  
    *['O' for i in range(9)],  
    *['P' for i in range(3)],  
    'Q',  
    *['R' for i in range(9)],  
    *['S' for i in range(9)],  
    *['T' for i in range(9)],  
    *['U' for i in range(9)],  
    *['V' for i in range(3)],  
    'W',  
    'X',  
    'Y',  
    *['Z' for i in range(2)]  
]
print("TAILLE INITIALE REGIME : ",len(lettresB))

def genealeaB(tab):
    return tab[random.randint(0, len(tab)-1)] 

# Fonction permettant de tirer une liste de n lettres aléatoires
def tirernlettreB(n,tab):
    l = []
    for i in range(n):
        l += genealeaB(tab)
    return l


regime = tirernlettreB(144,lettresB) #le deck
mainBC = enleverNLettres(regime,3)


print("REGIME : ",regime)
print("MAINBC : ",mainBC)

@app.route('/lettresBS')
def lettresBS():
    return jsonify({"letters" : regime})

@app.route('/lettresBC')
def lettresBC():
    return jsonify({"letters" : regime,"mainBC":mainBC})


@app.route('/loginBS')
def loginBS():
    return render_template('loginBS.html')


@app.route('/loginBC')
def loginBC():
    return render_template('loginBC.html')

@app.route('/loginBCa')
def loginBCa():
    return render_template('loginBCa.html')

@app.route('/bananaS/<variable>')
def bananaS(variable):
    return render_template('bananaS.html')


@app.route('/bananaC/<variable>')
def bananaC(variable):
    return render_template('bananaC.html')

@app.route('/bananaCa/<variable>')
def bananaCa(variable):
    return render_template('bananaCa.html')


@socketio.on("validerMotBS") #doit renvoyer un booléen #étape 1 : à l'horizontale
#étape 2 : à la verticale
def validerMotBS(tabMots): #envoie qu'au gagnant
    print("VALIDERMOTBS")
    print("TABMOT[H] : ",tabMots['H'])
    print("TABMOT[V] : ",tabMots['V'])
    boolRep = True
    for mot in tabMots['H'] :
        if len(mot)>1 and " " not in mot: 
            print("le mot : "+mot+" est un mot : "+("1"if motdansledico(mot) else"0"))
            boolRep = boolRep & motdansledico(mot)
    for mot in tabMots['V'] :
        if len(mot)>1 and " " not in mot:
            print("le mot : "+mot+" est un mot : "+("1"if motdansledico(mot) else"0"))
            boolRep = boolRep & motdansledico(mot)
    print("boolRep ETAT FINALE : ",boolRep)
    emit("BSMotValider",boolRep)

@socketio.on("validerMotBSJuste") #doit renvoyer un booléen #étape 1 : à l'horizontale
#étape 2 : à la verticale
def validerMotBSJuste(tabMots): #envoie qu'au gagnant
    print("VALIDERMOTBSJuste")
    print("TABMOT[H] : ",tabMots['H'])
    print("TABMOT[V] : ",tabMots['V'])
    boolRep = True
    for mot in tabMots['H'] :
        if len(mot)>1 and " " not in mot : 
            print("le mot : "+mot+" est "+("dans le dico"if motdansledico(mot) else"pas dans le dico"))
            boolRep = boolRep & motdansledico(mot)
    for mot in tabMots['V'] :
        if len(mot)>1 and " " not in mot :
            print("le mot : "+mot+" est "+("dans le dico"if motdansledico(mot) else"pas dans le dico"))
            boolRep = boolRep & motdansledico(mot)
    print("boolRep ETAT FINALE : ",boolRep)
    emit("BSMotValider",boolRep)

def enleverNLettresRand(tab,n):
    lSup = []
    for i in range(n):
        randomIndice = random.randint(0, len(tab)-1)
        print("RANDOM INDICE : ",randomIndice)
        print("TAB AVANT : ",tab)
        lSup.append(tab.pop(randomIndice))
        print("TAB APRES :",tab)
    return lSup

@socketio.on("piocheBS") #doit renvoyer un booléen #étape 1 : à l'horizontale
#étape 2 : à la verticale
def piocheBS(data):
    if data['nbTuiles'] <= len(noms_joueursBS[data['nomJoueur']]['regime']) :
        print("Une pioche a été effectué de ",data['nbTuiles']," tuiles par "+data['nomJoueur'])
        print("REGIME : ",noms_joueursBS[data['nomJoueur']]['regime'])
        print("nbTuiles : ",data['nbTuiles'])
        pioche = enleverNLettresRand(noms_joueursBS[data['nomJoueur']]['regime'],data['nbTuiles'])
        print("PIOCHE : ",pioche)
        strP = ""
        for l in pioche :
            strP+=l
        print("EN STRING CA FAIT : ",strP)
        emit("piocheBS",{'pioche':pioche,'nbTuilesRestantes':len(noms_joueursBS[data['nomJoueur']]['regime'])})
    else :
        emit("piocheEchoueeBS",{'message':'La pioche a échouée.'})

noms_joueursBS = {} #dictionnaire qui contient les joueurs de BANANA SOLITAIRE
from inspect import getmembers
from pprint import pprint


@socketio.on('nbTuilesBS')
def configNbTuilesBS(data):
    pprint(data)
    print("NOM : ",data['nomJoueur'])
    if data['nomJoueur'] not in noms_joueursBS :
        if data['nbTuiles']<=21 and data['nbTuiles'] > 0 :
            num_joueur = len(noms_joueursBS)  
            noms_joueursBS[data['nomJoueur']] = {'nbTuiles':data['nbTuiles'],'numJoueur':num_joueur}
            print(f"{data['nomJoueur']} est entré(e) dans la partie")
            #pprint(noms_joueursBS)
            emit("entreeBS",{'numJoueur':num_joueur})
        else :
            emit("errNbTuilesBS",{'message':'Veuillez insérer un nombre de tuile compris entre 0 et 21 (compris).'})
    else :
        emit('nomDejaUtiliséBS', {'message': "Ce nom est déjà utilisé."})

@socketio.on('quiJeSuisBS')
def tuEsBS(data):
    trouve = False
    print("QUI SUIS JE ")
    pprint(data)
    #pprint(noms_joueursBS)
    print("FIN QUI SUIS JE ")
    for nom,info in noms_joueursBS.items() :
        print("NOM : ",nom)
        #pprint(info)
        if info['numJoueur']==data['numJoueur'] :
            trouve = True
            emit('tuEsBS',{'nomJoueur':nom,'numJoueur':info['numJoueur'],'nbTuiles':info['nbTuiles']})
    if not trouve :
        emit('jeNeSaisPasBS',{'message':"Votre nom n'est pas enregistré dans la base de donnée."})

@socketio.on('main&regimeBS')
def mainEtRegimeBS(data):
    print("MAIN & REGIME")
    pprint(data)
    noms_joueursBS[data['nomJoueur']]['regime']=lettresB.copy()
    #pprint(noms_joueursBS)
    emit("main&regimeBS",{'regime':lettresB})

@socketio.on('ciaoJoueurBS')
def ciaoJoueur(data):
    print("ciao "+data['nomJoueur'])
    numJoueurASupp = noms_joueursBS[data['nomJoueur']]['numJoueur'] ; print("numJoueur A supp : ",numJoueurASupp)
    for nom,info in noms_joueursBS.items():
        if info['numJoueur'] > numJoueurASupp :
            emit("changementNumBS",{'numJoueur':info['numJoueur']},broadcast=True)
            info['numJoueur'] -= 1
    del noms_joueursBS[data['nomJoueur']]
    emit("ciaoJoueurBS")

@socketio.on('rejouerBS')
def ciaoJoueur(data):
    print(data['nomJoueur']+" veut rejouer")
    emit("rejouerBS")

#BANANA CHRONO


noms_joueursAttenteBC = {}
noms_joueursBC = {}
@socketio.on('nbTuilesBC')
def configNbTuilesBC(data):
    pprint(data)
    print("NOM : ",data['nomJoueur'])
    if data['nomJoueur'] not in noms_joueursBC and data['nomJoueur'] not in noms_joueursAttenteBC :
        if data['nbTuiles']<=21 and data['nbTuiles'] > 0 :
            #on recherche dans la file d'attente un autre joueur ayant choisi le mm nombre de tuiles
            trouve = False
            for nom,nbTuiles in noms_joueursAttenteBC.items() :
                if data['nbTuiles']==nbTuiles :
                    #on a deux joueurs qui peuvent jouer
                    regime = lettresB.copy()
                    main = enleverNLettresRand(regime,data['nbTuiles'])
                    num_joueur1 = len(noms_joueursBC)  
                    num_joueur2 = len(noms_joueursBC)+1
                    noms_joueursBC[nom] = {'numJoueur':num_joueur1,'nbTuiles':nbTuiles,'regime':regime,'main':main,'id':num_joueur1+num_joueur2}
                    noms_joueursBC[data['nomJoueur']] = {'numJoueur':num_joueur2,'nbTuiles':nbTuiles,'regime':regime,'main':main,'id':num_joueur1+num_joueur2}
                    print("Lancement d'une partie entre "+nom+" et "+data['nomJoueur']+" avec ",nbTuiles," tuiles.")
                    emit("entreeBC",{'numJoueur':num_joueur2,'nomJoueur':data['nomJoueur']})
                    emit("entreeBC",{'numJoueur':num_joueur1,'nomJoueur':nom},broadcast=True)
                    trouve = True
                    del noms_joueursAttenteBC[nom]
            if not trouve :
                noms_joueursAttenteBC[data['nomJoueur']]=data['nbTuiles']
                emit("attenteJoueurBC")
        else :
            emit("errNbTuilesBC",{'message':'Veuillez insérer un nombre de tuile compris entre 0 et 21 (compris).'})
    else :
        emit('nomDejaUtiliséBC', {'message': "Ce nom est déjà utilisé."})

@socketio.on('quiJeSuisBC')
def tuEsBC(data):
    trouve = False
    print("QUI SUIS JE ")
    pprint(data)
    #pprint(noms_joueursBC)
    print("FIN QUI SUIS JE ")
    for nom,info in noms_joueursBC.items() :
        print("NOM : ",nom)
        #pprint(info)
        if info['numJoueur']==data['numJoueur'] :
            trouve = True
            emit('tuEsBC',{'nomJoueur':nom,'numJoueur':info['numJoueur'],'nbTuiles':info['nbTuiles'],'id':info['id']})
    if not trouve :
        emit('jeNeSaisPasBC',{'message':"Votre nom n'est pas enregistré dans la base de donnée."})

@socketio.on('main&regimeBC')
def mainEtRegimeBC(data):
    print("MAIN & REGIME")
    pprint(data)
    #pprint(noms_joueursBC)
    emit("main&regimeBC",{'main':noms_joueursBC[data['nomJoueur']]['main'],'regime':noms_joueursBC[data['nomJoueur']]['regime']})

@socketio.on('ciaoJoueurBC')
def ciaoJoueurBC(data):
    #permet de revenir à l'accueil, les deux joueurs de la partie reviennent à l'accueil
    print("ciao "+data['nomJoueur'])
    nomsASupp = []
    numASupp = 1000
    for nom,info in noms_joueursBC.items() :
        if info['id'] == data['id'] :
            emit("ciaoJoueurBC",{'nomJoueur':nom}) #il va le recevoir plusieurs fois, à améliorer
            emit("ciaoJoueurBC",{'nomJoueur':nom},broadcast=True)
            nomsASupp.append(nom)
            numASupp = info['numJoueur']
    for nom,info in noms_joueursBC.items() :
        if info['numJoueur']>numASupp :
            info['numJoueur'] -= 2
            emit("changementNumBC",{'numJoueur':info['numJoueur']},broadcast=True)
    for nom in nomsASupp :
        del noms_joueursBC[nom]


@socketio.on('goLoginBC')
def goLoginBC(data):
    print(data['nomJoueur']+" veut aller au login")
    nomsASupp = []
    numASupp = 1000
    for nom,info in noms_joueursBC.items() :
        if info['id'] == data['id'] :
            emit("goLoginBC",{'nomJoueur':nom})
            emit("goLoginBC",{'nomJoueur':nom},broadcast=True)
            numASupp = info['numJoueur']
            nomsASupp.append(nom)
    for nom,info in noms_joueursBC.items() :
        if info['numJoueur']>numASupp :
            emit("changementNumBC",{'numJoueur':info['numJoueur']},broadcast=True)
            info['numJoueur'] -= 2
    for nom in nomsASupp :
        del noms_joueursBC[nom]


@socketio.on("validerMotBCJuste") #doit renvoyer un booléen #étape 1 : à l'horizontale
#étape 2 : à la verticale
def validerMotBCJuste(data): #envoie qu'au gagnant
    tabMots = data['tabMots']
    print("VALIDERMOTBSJuste")
    print("TABMOT[H] : ",tabMots['H'])
    print("TABMOT[V] : ",tabMots['V'])
    boolRep = True
    for mot in tabMots['H'] :
        if len(mot)>1 and " " not in mot : 
            print("le mot : "+mot+" est "+("dans le dico"if motdansledico(mot) else"pas dans le dico"))
            boolRep = boolRep & motdansledico(mot)
    for mot in tabMots['V'] :
        if len(mot)>1 and " " not in mot :
            print("le mot : "+mot+" est "+("dans le dico"if motdansledico(mot) else"pas dans le dico"))
            boolRep = boolRep & motdansledico(mot)
    print("boolRep ETAT FINALE : ",boolRep)
    for nom,info in noms_joueursBC.items():
        print(nom+" a l'id : ",info['id']," comparé à l'id : ",data['id'])
        if info['id']==data['id'] :
            print(nom+" est in")
            emit("BCMotValider",{'boolRep':boolRep,'nomJoueurV':nom,'nomJoueurJ':data['nomJoueur']})
            emit("BCMotValider",{'boolRep':boolRep,'nomJoueurV':nom,'nomJoueurJ':data['nomJoueur']},broadcast=True)


#BANANA CAFE


noms_joueursAttenteBCa = {}
noms_joueursBCa = {}
partiesBCa = {}
idPartieBCa = 0
@socketio.on('entreeBCa')
def entreeBCa(data):
    global idPartieBCa
    pprint(data)
    print("NOM : ",data['nomJoueur'])
    print("ID PARTIE : ",idPartieBCa)
    if data['nomJoueur'] not in noms_joueursBCa and data['nomJoueur'] not in noms_joueursAttenteBCa :
        if len(noms_joueursAttenteBCa) < 8 :
            #on recherche dans la file d'attente un autre joueur ayant choisi le mm nombre de tuiles
            #on a deux joueurs qui peuvent jouer
            num_joueur1 = len(noms_joueursBCa)  
            noms_joueursBCa[data['nomJoueur']] = {'numJoueur':num_joueur1,'id':idPartieBCa}
            print(f"{data['nomJoueur']} est entré(e) dans la partie")
            noms_joueursAttenteBCa[data['nomJoueur']] = {'numJoueur':num_joueur1}
            socketio.emit("entreeBCa",{'numJoueur':num_joueur1,'nomJoueur':data['nomJoueur'],'idPartie':idPartieBCa,'joueursEnAttente':noms_joueursAttenteBCa,'mess':"JE 1"})
            #emit("entreeBCa",{'numJoueur':num_joueur1,'nomJoueur':data['nomJoueur'],'idPartie':idPartieBCa,'joueursEnAttente':noms_joueursAttenteBCa, 'mess':"JE 2"},broadcast=True)
            if len(noms_joueursAttenteBCa)>=2 :
                socketio.emit("lancementPossibleBCa",{'joueurs':noms_joueursAttenteBCa})
            emit("peutQuitterBCa")
            regime = lettresB.copy()
            if idPartieBCa not in partiesBCa :
                partiesBCa[idPartieBCa] = {'nomsJoueurs':[data['nomJoueur']],'regime':regime}
            else :
                partiesBCa[idPartieBCa]['nomsJoueurs'].append(data['nomJoueur'])
                
        else :
            emit('partiePleineBCa',{'message':'Malheureusement, la partie est pleine.'})
    else :
        emit('nomDejaUtiliséBCa', {'message': "Ce nom est déjà utilisé."})



@socketio.on('getDonneesBCa')
def getDonneesBca():
    print("getDonneeBCa")
    emit("getDonneesBCa",{'joueursEnAttente':noms_joueursAttenteBCa})

@socketio.on('lancerLaPartieBCa')
def lancerLaPartieBCa(data):
    global idPartieBCa
    global noms_joueursAttenteBCa
    print("lancerLaPartieBCa")
    socketio.emit("lancerLaPartieBCa",{'joueurs':noms_joueursAttenteBCa})
    noms_joueursAttenteBCa = {}
    socketio.emit("getDonneesBCa",{'joueursEnAttente':noms_joueursAttenteBCa})
    idPartieBCa += 1 #une partie vient de passer


@socketio.on('quitterLaPartieBCa')
def quitterLaPartieBCa(data):
    print("quitterLaPartieBCa")
    numASupp = noms_joueursAttenteBCa[data['nomJoueur']]['numJoueur']
    del noms_joueursAttenteBCa[data['nomJoueur']]
    del noms_joueursBCa[data['nomJoueur']]
    partiesBCa[data['id']]['nomsJoueurs'].remove(data['nomJoueur'])
    for nom,info in noms_joueursAttenteBCa.items():
        if info['numJoueur'] > numASupp :
            info['numJoueur'] -= 1
    print("cond")
    pprint(noms_joueursAttenteBCa)
    if len(noms_joueursAttenteBCa.keys())<2:
        for nom in noms_joueursAttenteBCa.keys():
            socketio.emit("supLancer",{'nomJoueur':nom})
    emit("supLancer",{'nomJoueur':data['nomJoueur']})
    socketio.emit("getDonneesBCa",{'joueursEnAttente':noms_joueursAttenteBCa})

@socketio.on('quiJeSuisBCa')
def tuEsBCa(data):
    trouve = False
    print("QUI SUIS JE ")
    pprint(data)
    #pprint(noms_joueursBCa)
    print("FIN QUI SUIS JE ")
    for nom,info in noms_joueursBCa.items() :
        print("NOM : ",nom)
        #pprint(info)
        if info['numJoueur']==data['numJoueur'] :
            trouve = True
            emit('tuEsBCa',{'nomJoueur':nom,'numJoueur':info['numJoueur'],'id':info['id']})
    if not trouve :
        emit('jeNeSaisPasBCa',{'message':"Votre nom n'est pas enregistré dans la base de donnée."})

@socketio.on('main&regimeBCa')
def mainEtRegimeBCa(data):
    print("MAIN & REGIME BCA")
    pprint(data)
    #pprint(noms_joueursBCa)
    if len(partiesBCa[data['idPartie']]['nomsJoueurs']) <= 4 :
        nbTuiles = 21
    elif len(partiesBCa[data['idPartie']]['nomsJoueurs']) <= 6 :
        nbTuiles = 15
    else :
        nbTuiles = 11
    main = enleverNLettresRand(partiesBCa[data['idPartie']]['regime'],nbTuiles)
    noms_joueursBCa[data['nomJoueur']]['main']=main
    print("La main de "+data['nomJoueur']+" est : ",main)
    print("Il reste ",len(partiesBCa[data['idPartie']]['regime'])," tuiles dans le régime.")
    emit("main&regimeBCa",{'main':main})

@socketio.on("piocheBCa") #doit renvoyer un booléen #étape 1 : à l'horizontale
#étape 2 : à la verticale
def piocheBCa(data):
    if data['nbTuiles'] <= len(partiesBCa[data['idPartie']]['regime']) and len(partiesBCa[data['idPartie']]['regime']) > len(partiesBCa[data['idPartie']]['nomsJoueurs']) :
        print("Une pioche a été effectué de ",data['nbTuiles']," tuiles par "+data['nomJoueur'])
        pioche = enleverNLettresRand(partiesBCa[data['idPartie']]['regime'],data['nbTuiles'])
        noms_joueursBCa[data['nomJoueur']]['main'] = [*noms_joueursBCa[data['nomJoueur']]['main'],*pioche] #rajouter la pioche dans la main
        print("La main du joueur "+data['nomJoueur']+" est : ",noms_joueursBCa[data['nomJoueur']]['main'])
        print("Il reste ",len(partiesBCa[data['idPartie']]['regime'])," tuiles dans le régime")
        strP = ""
        for l in pioche :
            strP+=l
        print("EN STRING CA FAIT : ",strP)
        emit("piocheBCa",{'pioche':pioche})
    else :
        emit("piocheEchoueeBCa",{'message':'La pioche a échouée.'})

@socketio.on("donDeTuileBCa")
def donDeTuileBCa(data):
    partiesBCa[data['idPartie']]['regime'].append(data['lettre'])
    print("Il reste désormais ",len(partiesBCa[data['idPartie']]['regime'])," tuiles dans le regime.")

@socketio.on('eliminationBCa')
def eliminationBCa(data):
    print("eliminationBCa")
    print(data['nomJoueur']+" est éliminé après un mauvais banané.")
    partiesBCa[data['idPartie']]['regime'] =[*partiesBCa[data['idPartie']]['regime'], *noms_joueursBCa[data['nomJoueur']]['main']] #on met sa main dans le régime
    print("Il reste ",len(partiesBCa[data['idPartie']]['regime'])," tuiles dans le régime")
    pprint(partiesBCa[data['idPartie']]['nomsJoueurs'])
    partiesBCa[data['idPartie']]['nomsJoueurs'].remove(data['nomJoueur'])
    pprint(partiesBCa[data['idPartie']]['nomsJoueurs'])
    del noms_joueursBCa[data['nomJoueur']]
    if (len(partiesBCa[data['idPartie']]['nomsJoueurs'])==1) :
        print(partiesBCa[data['idPartie']]['nomsJoueurs'][0]+" est vainqueur par forfait.")
        socketio.emit("vainqueurBCa",{'nomJoueur':partiesBCa[data['idPartie']]['nomsJoueurs'][0],'idPartie':data['idPartie']}) #vainqueur par forfait
    emit("eliminationBCa")

@socketio.on("validerMotBCaJuste") #doit renvoyer un booléen #étape 1 : à l'horizontale
#étape 2 : à la verticale
def validerMotBCJuste(data): #envoie qu'au gagnant
    tabMots = data['tabMots']
    print("VALIDERMOTBSJuste")
    print("TABMOT[H] : ",tabMots['H'])
    print("TABMOT[V] : ",tabMots['V'])
    boolRep = True
    for mot in tabMots['H'] :
        if len(mot)>1 and " " not in mot : 
            print("le mot : "+mot+" est "+("dans le dico"if motdansledico(mot) else"pas dans le dico"))
            boolRep = boolRep & motdansledico(mot)
    for mot in tabMots['V'] :
        if len(mot)>1 and " " not in mot :
            print("le mot : "+mot+" est "+("dans le dico"if motdansledico(mot) else"pas dans le dico"))
            boolRep = boolRep & motdansledico(mot)
    print("boolRep ETAT FINALE : ",boolRep)
    for nom,info in noms_joueursBCa.items():
        print(nom+" a l'id : ",info['id']," comparé à l'id : ",data['id'])
        if info['id']==data['id'] :
            print(nom+" est in")
            emit("BCaMotValider",{'boolRep':boolRep,'nomJoueurV':nom,'nomJoueurJ':data['nomJoueur']})
            emit("BCaMotValider",{'boolRep':boolRep,'nomJoueurV':nom,'nomJoueurJ':data['nomJoueur']},broadcast=True)

@socketio.on('ciaoJoueurBCa')
def ciaoJoueurBCa(data):
    #permet de revenir à l'accueil, les deux joueurs de la partie reviennent à l'accueil
    print("ciao "+data['nomJoueur'])
    nomsASupp = []
    numASupp = 1000
    for nom,info in noms_joueursBCa.items() :
        if info['id'] == data['id'] :
            socketio.emit("ciaoJoueurBCa",{'nomJoueur':nom}) 
            nomsASupp.append(nom)
            numASupp = info['numJoueur']
    nbASupp = len(nomsASupp)
    for nom,info in noms_joueursBCa.items() :
        if info['numJoueur']>numASupp :
            info['numJoueur'] -= nbASupp
            emit("changementNumBCa",{'numJoueur':info['numJoueur'],'nbJoueurs':nbASupp},broadcast=True)
    for nom in nomsASupp :
        del noms_joueursBCa[nom]
    del partiesBCa[data['id']]

@socketio.on('goLoginBCa')
def goLoginBCa(data):
    print(data['nomJoueur']+" veut aller au login")
    nomsASupp = []
    numASupp = 1000
    for nom,info in noms_joueursBCa.items() :
        if info['id'] == data['id'] :
            socketio.emit("goLoginBCa",{'nomJoueur':nom})
            numASupp = info['numJoueur']
            nomsASupp.append(nom)
    nbASupp = len(nomsASupp)
    for nom,info in noms_joueursBCa.items() :
        if info['numJoueur']>numASupp :
            emit("changementNumBCa",{'numJoueur':info['numJoueur'],'nbJoueurs':nbASupp},broadcast=True)
            info['numJoueur'] -= nbASupp
    for nom in nomsASupp :
        del noms_joueursBCa[nom]
    del partiesBCa[data['idPartie']]

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=8888)