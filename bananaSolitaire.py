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
  'A', 'A', 'A', 'A', 'A', 'A', 'A', 'A', 'A', 'A', 'A', 'A', 'A', 'A', 
  'B', 'B', 'B',
  'C', 'C', 'C', 'C',
  'D', 'D', 'D', 'D',
  'E', 'E', 'E', 'E', 'E', 'E', 'E', 'E', 'E', 'E', 'E', 'E', 'E', 'E', 'E', 'E', 'E', 'E', 'E',
  'F', 'F', 'F',
  'G', 'G',
  'H', 'H',
  'I', 'I', 'I', 'I', 'I', 'I', 'I', 'I', 'I', 'I', 'I', 'I',
  'J',
  'K',
  'L', 'L', 'L', 'L', 'L', 'L', 'L',
  'M', 'M', 'M', 'M',
  'N', 'N', 'N', 'N', 'N', 'N', 'N', 'N', 'N',
  'O', 'O', 'O', 'O', 'O', 'O', 'O', 'O', 'O',
  'P', 'P', 'P',
  'Q',
  'R', 'R', 'R', 'R', 'R', 'R', 'R', 'R', 'R',
  'S', 'S', 'S', 'S', 'S', 'S', 'S', 'S', 'S',
  'T', 'T', 'T', 'T', 'T', 'T', 'T', 'T', 'T',
  'U', 'U', 'U', 'U', 'U', 'U', 'U', 'U', 'U',
  'V', 'V', 'V',
  'W',
  'X',
  'Y', 'Y',
  'Z', 'Z', 'Z', 'Z', 'Z', 'Z', 'Z', 'Z', 'Z', 'Z', 'Z', 'Z'
]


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

@app.route('/bananaS')
def bananaS():
    return render_template('bananaS.html')


@app.route('/bananaC')
def bananaC():
    return render_template('bananaC.html')

@app.route('/bananaCa')
def bananaCa():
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

@socketio.on("validerMotBC") #envoie à tout le monde
#étape 2 : à la verticale
def validerMotBC(tabMots):
    print("VALIDERMOTBC")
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
    socketio.emit("BSMotValider",boolRep)

@socketio.on("piocheBS") #doit renvoyer un booléen #étape 1 : à l'horizontale
#étape 2 : à la verticale
def piocheBS(num):
    print("Une pioche a été effectué de ",num)
    if num <= len(regime) :
        pioche = tirernlettreB(num,regime)
        print("PIOCHE DE : ",pioche)
        strP = ""
        for l in pioche :
            strP+=l
        print("EN LETTRE CA FAIT : ",strP)
        emit("piocheBS",pioche)
    else :
        emit("piocheEchouee")



if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=8888)