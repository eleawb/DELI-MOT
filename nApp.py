from flask import Flask, render_template, jsonify, request
from flask_socketio import SocketIO, emit
import random
import spacy #pour les type
import requests
from bs4 import BeautifulSoup #pour chercher dans wikwik les def 



app = Flask(__name__)
socketio = SocketIO(app)

nlp = spacy.load("fr_core_news_sm") # adapter spacy pour des mot fr

nb_courant_joueurs = 0

noms_joueurs = []
nb_joueurs = 2   # (la je mets 2 pour les tests car c'est embettant sinon) Nombre maximum de joueurs


@app.route('/')
def connexion():
    return render_template('index.html')

@app.route('/LoginMotLePlusLong')
def MLPL():
    return render_template('connection.html')

@app.route('/connection2')
def connection2():
    return render_template('connection2.html')

@app.route('/jeu/<variable>')
def jeu(variable):
    return render_template('jeu.html')

@app.route('/jeu2/<variable>')
def jeu2(variable):
    return render_template('jeu2.html')


@app.route('/choixMLPL/<variable>')
def choix(variable):
    return render_template('choix.html')

#variante mot le plus long Scrabble
@app.route('/jeuScrab')
def jeuScrab():
    return render_template('mlplScrabble.html')

# Partie pour gérer le jeu
with open('listemotfr.txt', 'r', encoding='utf-8') as file:
    limots = [line.strip() for line in file]

def motdansledico(m):
    if m not in limots:
        return False
    else:
        return True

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




# lettres qui va etre utilisé plus tard pour des c et des l 
#lettres_globales = tirernlettre(8)



# Route pour servir les fichiers statiques depuis le dossier templates
@app.route('/templates/<filename>')
def serve_file(filename):
    return send_from_directory('templates', filename)

@app.route('/lettresOptiM')
def moptiMot():
    return jsonify({"letters" : lettres_motOpti, "reste" : lettresPourOptiMot})


mots_joueursMLPL = []
mots_joueursScrabble = []

def motoptinormal():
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
    return res

def determiner_gagnant(joueurs, mot_optimal):
    """
    joueurs : liste de dictionnaires [{'joueur': 'Joueur1', 'mot': 'abc'}, {'joueur': 'Joueur2', 'mot': 'abcd'}]
    mot_optimal : str : le mot optimal de la partie
    """
    # Filtrer les joueurs qui ont soumis un mot
    joueurs_avec_mot = [j for j in joueurs if j['mot']]
    
    if not joueurs_avec_mot:
        return "Aucun gagnant :("

    if len(joueurs_avec_mot) == 1:
        joueur = joueurs_avec_mot[0]
        if len(joueur['mot']) == len(mot_optimal):
            return f"Vainqueur : {joueur['joueur']} ! Bravo, {joueur['joueur']} a trouvé un mot optimal :)"
        else:
            return f"Vainqueur : {joueur['joueur']} ! Bravo :)"

    # Si deux joueurs ont soumis un mot
    joueur1, joueur2 = joueurs_avec_mot
    mot1, mot2 = joueur1['mot'], joueur2['mot']

    # Vérifier si un ou deux joueurs ont trouvé un mot optimal
    a_trouve_optimal = lambda mot: len(mot) == len(mot_optimal)
    if a_trouve_optimal(mot1) and a_trouve_optimal(mot2):
        return "Bravo ! Vous avez tous les 2 trouvé un mot optimal !"
    elif a_trouve_optimal(mot1):
        return f"Vainqueur : {joueur1['joueur']} ! Bravo, {joueur1['joueur']} a trouvé un mot optimal :)"
    elif a_trouve_optimal(mot2):
        return f"Vainqueur : {joueur2['joueur']} ! Bravo, {joueur2['joueur']} a trouvé un mot optimal :)"

    # Sinon, comparer la longueur des mots
    if len(mot1) > len(mot2):
        return f"Vainqueur : {joueur1['joueur']} ! Bravo :)"
    elif len(mot2) > len(mot1):
        return f"Vainqueur : {joueur2['joueur']} ! Bravo :)"
    else:
        return "Aucun gagnant :("


@socketio.on('submitWord')
def submitword(data):
    mot = data.get('word')
    nom_joueur = data.get('nom_joueur')
    
    # Vérification de l'existence du mot dans le dictionnaire
    with open('listemotfr.txt', 'r', encoding='utf-8') as file:
        mots = file.read().splitlines()
        if mot not in mots:
            print(f"Mot '{mot}' non trouvé dans le dictionnaire.")
            emit('error', {'message': f"Raté,{mot} n'est pas dans le dictionnaire."})
            return
        
        print(f"Mot reçu : {mot}")
        mots_joueursMLPL.append({"mot": mot, "joueur": nom_joueur})
        print(f"Liste des mots : {mots_joueursMLPL}")
        
        # Ne pas émettre 'wordSubmitted' tant que la longueur de mots_joueursMLPL n'est pas égale à 2
        if len(mots_joueursMLPL) == 2:
            # Si 2 joueurs ont soumis un mot, émettre l'événement 'wordSubmitted' avec la liste des mots
            emit('wordSubmitted', {'mots_joueursMLPL': mots_joueursMLPL}, broadcast=True)

            # Déterminer le gagnant et envoyer le message de victoire
            message_vainqueur = determiner_gagnant(mots_joueursMLPL, motoptinormal())
            emit('message_vainqueur', {'message': message_vainqueur}, broadcast=True)
        else:
            print(f"Nombre de mots soumis : {len(mots_joueursMLPL)}, en attente du deuxième joueur.")



@app.route('/getWordsMLPL', methods=['GET'])
def get_wordsMLPL():
    return jsonify({"mots_joueursMLPL": mots_joueursMLPL}), 200

@app.route('/getWordsScrabble', methods=['GET'])
def get_wordsScrabble():
    print("test des mots joueurs scrabbles : ", mots_joueursScrabble)
    return jsonify({"mots_joueursScrabble": mots_joueursScrabble}), 200

@app.route('/joueursResultats', methods =['GET'])
def get_joueursResultats():
    return jsonify(joueurs_resultats)

def type_fr(pos_tag):
    pos_mapping = {
        "PROPN": "nom propre",
        "NOUN": "nom commun",
        "VERB": "verbe",
        "ADJ": "adjectif",
        "AUX" : "verbe auxilliaire",
        "ADV": "adverbe",
        "PRON": "pronom",
        "ADP": "préposition",
        "DET": "déterminant",
        "NUM": "nombre",
        "CONJ": "conjonction",
        "INTJ": "interjection",
        "PART": "particule",
        "PUNCT": "ponctuation",
        "SYM": "symbole",
        "X": "autre"
    }
    return pos_mapping.get(pos_tag, "type inconnu")



def obtenir_definition_wikwik(mot):
    mot=mot.lower()
    url = f"https://fr.wikwik.org/{mot}"
    try:
        # Requête pour récupérer le contenu de la page
        response = requests.get(url)
        response.raise_for_status()  # Vérifie que la requête a réussi

        # Forcer l'encodage en UTF-8
        response.encoding = "utf-8"

        # Parse le contenu HTML avec BeautifulSoup
        soup = BeautifulSoup(response.text, "html.parser")

        # Localise la section des définitions (balise spécifique à wikwik)
        definition_section = soup.find("ul")  # La première liste non ordonnée

        if definition_section:
            # Récupérer tous les éléments de définition dans la liste
            definitions = definition_section.find_all("li", recursive=False)
            if definitions:
                # Prendre la première définition
                definition_complete = definitions[0].get_text()

                # Extraire la partie après l'avant-dernier point
                # On découpe par les points et prend tout après l'avant-dernier
                parties = definition_complete.split(".")
                if len(parties) > 2:
                    definition_apres_nature = ".".join(parties[-2:]).strip()
                    return f"{definition_apres_nature}"
                else:
                    return f"{definition_complete}"  # Si pas de structure standard
        return f"Aucune définition trouvée pour {mot} sur wikwik."
    except Exception as e:
        return f"Erreur lors de la récupération de la définition : {e}"


@app.route('/motOpti', methods=['GET'])
def motopti():

    print("lettres qui va etre utilisé pour le mot opti: ",lettres_globales)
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
    if res:
        doc = nlp(res)
        # Récupère le type grammatical du premier token (par exemple, 'VERB', 'NOUN', etc.)
        type_mot = type_fr(doc[0].pos_)
    else:
        type_mot = "Inconnu"

    defi=obtenir_definition_wikwik(res)
    return jsonify({"motOpti": res, "typeMot": type_mot, "def": defi})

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

#lettres qui vont etre utilisé pour mot le plus long
lettres_globales = []

@socketio.on('lettresMLPL')
def lettresMLPL():
    emit('letters', {"letters": lettres_globales})

#réception lettres pour choix.html
@socketio.on('lettresJeu')
def handle_lettres_jeu(data):
    global lettres_globales
    print(f"Lettres reçues pour le jeu: {data['lettres']}")
    lettres_globales = data['lettres'] # mettre à jour les lettres

# Partie pour gérer la page de connexion
@socketio.on('connect')
def handle_connect():
    global lettres_globales
    # on envoie la liste actuelle des joueurs au client pr gérer les resultats
    socketio.emit('nomsDesJoueurs', noms_joueurs)
    emit('majJoueurs', [{'nom': nom, 'numJoueur': i + 1} for i, nom in enumerate(noms_joueurs)])
    if lettres_globales :
        print(f"Envoi des lettres au client: {lettres_globales}") #debug ÇA MARCHE
        emit('lettresPourJeu', lettres_globales) #envoie les lettres pr les afficher
    else :
        print("lettres_globales est vide !") #debug
        emit('letters', {"letters": []})


#pour scrabble ca
dico_lettres = {
    'A': 1, 'E': 1, 'I': 1, 'L': 1, 'N': 1, 'R': 1,
    'O': 1, 'S': 1, 'T': 1, 'U': 1, 'D': 2, 'G': 2, 'M': 2,
    'B': 3, 'C': 3, 'P': 3, 'F': 4, 'H': 4, 'V': 4, 'J': 8,
    'Q': 8, 'K': 10, 'W': 10, 'X': 10, 'Y': 10, 'Z': 10
}

joueurs_resultats = []

Scores_totales= {nom: 0 for nom in noms_joueurs}
print(f"Scores initiaux : {Scores_totales}")

def mettre_a_jour_score(nom_joueur, score):
    if nom_joueur in Scores_totales:
        Scores_totales[nom_joueur] += score
    else:
        Scores_totales[nom_joueur] = score  # Sécurité (ne devrait pas arriver normalement)

@socketio.on('signalJeVeuxLesScores')
def envoiDesScores():
    emit('JeTenvoieLesScores', Scores_totales)

#submitword pour scrabble 
@app.route('/submitWord', methods=['POST'])
def submit_word():
    """
    Endpoint pour soumettre un mot et mettre à jour les scores.
    """
    mot = request.json.get('word')
    nom_joueur = request.json.get('nom_joueur')
    print("nom du joueur :", nom_joueur, "mot soumis :", mot)  # debug
    
    # Vérification de l'existence du mot dans le dictionnaire
    with open('listemotfr.txt', 'r', encoding='utf-8') as file:
        mots = file.read().splitlines()
        if mot not in mots:
            print(f"Mot '{mot}' non trouvé dans le dictionnaire.")
            mot = ""
            joueurs_resultats.append({'nom': nom_joueur, 'mot': mot, 'score': 0})
            mots_joueursScrabble.append(mot)
            socketio.emit('wordSubmitted', {'mots_joueursScrabble': mots_joueursScrabble})
            return jsonify({"error": f"Attention, {mot} n'est pas dans le dictionnaire."}), 400
        else:
            print(f"Mot reçu : {mot}")
            # Calcul du score
            total = sum(dico_lettres.get(lettre.upper(), 0) for lettre in mot)
            
            # Ajouter les résultats du joueur
            joueurs_resultats.append({'nom': nom_joueur, 'mot': mot, 'score': total})
            joueurs_resultats.sort(key=lambda x: x['score'], reverse=True)
            mots_joueursScrabble.append(mot)
            
            # Mettre à jour le score total
            mettre_a_jour_score(nom_joueur, total)
            print(f"Scores totaux mis à jour : {Scores_totales}")
            
            # Émettre les résultats
            socketio.emit('wordSubmitted', {'mots_joueursScrabble': mots_joueursScrabble})
            return jsonify({"message": "Mot reçu avec succès"}), 200
        
@app.route('/ptsdansmots', methods=['GET'])
def ptsdansmots(mot):
    pts = 0
    for v in mot.upper():
        if v in ["A", "E", "I", "L", "N","R", "0", "S", "T", "U"]:
            pts+=1
        else :
            if v in ["D", "G", "M"]:
                pts+=2
            else :
                if v in ["B", "C", "P"]:
                    pts+=3
                else :
                    if v in ["F", "H", "V"] :
                        pts+=4
                    else :
                        if v in ["J", "Q"] :
                            pts+=8
                        else :
                            if v in ["K", "W", "X", "Y", "Z"]:
                                pts+=10
    return {"ptsdansmot": pts}

@app.route('/motOptiPts', methods=['GET'])
def motOptiPts():
    pts=0
    res=""
    l = lettres_globales
    print(f"lettres_globales : {l}") #debug

    for mot in limots :
        if len(mot)<=len(l):
            copiel=list(l)
            if lettredansmot(copiel,mot):
                mot_pts = ptsdansmots(mot) # Appel de ptsdansmots avec POST
                if mot_pts["ptsdansmot"] > pts:
                    res = mot.upper()
                    pts = mot_pts["ptsdansmot"]
    print(f"Mot optimal : {res}, Points : {pts}") # Debug
    return jsonify({"motOpti": res, "motOptiPts": pts})

@app.route('/motOptiPtsIndice', methods=['GET'])
def motOptiPtsIndice():
    pts=0
    res=""
    l = lettres_globales
    print(f"lettres_globales : {l}") #debug

    for mot in limots :
        if len(mot)<=len(l):
            copiel=list(l)
            if lettredansmot(copiel,mot):
                mot_pts = ptsdansmots(mot) # Appel de ptsdansmots avec POST
                if mot_pts["ptsdansmot"] > pts:
                    res = mot.upper()
                    pts = mot_pts["ptsdansmot"]
    if res:
        doc = nlp(res)
        # Récupère le type grammatical du premier token (par exemple, 'VERB', 'NOUN', etc.)
        type_mot = type_fr(doc[0].pos_)
    else:
        type_mot = "Inconnu"

    defi=obtenir_definition_wikwik(res)
    return jsonify({"motOpti": res, "typeMot": type_mot, "def": defi})


lettres_choisies = []

#option partie normale sélectionnée
@socketio.on('demarrerPartieNormale')
def handle_demarrer_partie_norm():
    if len(lettres_choisies) == 8 :
        # Émettre un événement pour rediriger tous les joueurs vers jeu.html
        emit('redirigerVersJeuNorm', broadcast=True)
    else:
        emit('messageErreur', {'message': "Veuillez tirer plus de lettres avant de démarrer la partie."})

#option partie scrabble sélectionnée
@socketio.on('demarrerPartieScrabble')
def handle_demarrer_partie_scrab():
    if len(lettres_choisies) == 8 :
        # Émettre un événement pour rediriger tous les joueurs vers partie scrabble
        emit('redirigerVersJeuScrab', {'url': '/jeuScrab'}, broadcast=True)
    else:
        emit('messageErreur', {'message': "Veuillez tirer plus de lettres avant de démarrer la partie."})

#tire une consonne aleatoire dans lettres
def genealeaconsonne():
    a = lettres[random.randint(0, len(lettres)-1)] 
    while not (a in ["B", "C", "D", "F", "G", "H", "J", "K", "L", "M", "N", "P", "Q", "R", "S", "T", "V", "W", "X", "Z"]):
        a= lettres[random.randint(0, len(lettres))] 
    return a 
    #compléxité en O(1)

#tire une voyelle aleatoire dans lettres
def genealeavoyelle():
 a = lettres[random.randint(0, len(lettres))] 
 while not (a in ["A", "E", "I", "O", "U","Y"]):
    a = lettres[random.randint(0, len(lettres))] 
 return a 
#compléxité en O(1)

@app.route('/tirage', methods=['POST'])
def tirage():
    choix = request.json.get('choix') # "voyelle" ou "consonne"
    if choix == "voyelle":
        lettre = genealeavoyelle()
    else:
        lettre = genealeaconsonne()
    lettres_choisies.append(lettre) # Ajouter la lettre choisie
    return jsonify({"lettre": lettre})

cpt = 0 

#compteur incrémenté s'affiche pr tous
@socketio.on('CompteurVisible')
def handle_CompteurVis(cpt):
    emit('CompteurVisible', cpt, broadcast=True)

#popup de la lettre s'afiche pr tous
@socketio.on('lettreTiree')
def handle_lettreTiree(lettre):
    global cpt
    cpt += 1 # le compteur est incrémenté à chaque lettre tirée
    emit('CompteurVisible', cpt, broadcast=True) # Envoyer le compteur à tous les clients
    emit('nvLettre', lettre, broadcast=True) # Afficher la lettre tirée à tous

@socketio.on("PARTIETERMINEESCRABBLE")
def partieTERMINEESCRABBLE():
    socketio.emit("terminus")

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



@socketio.on("PARTIETERMINEE")
def partieTERMINEE():
    message_vainqueur = determiner_gagnant(mots_joueursMLPL, motoptinormal() )

    # Émettre le message à tous les clients
    emit('message_vainqueur', {'message': message_vainqueur}, broadcast=True)

@socketio.on('rejouerMLPL')
def rejouerMLPL():
    global lettres_globales
    lettres_globales=tirernlettre(8)
    global mots_joueursMLPL
    mots_joueursMLPL = []
    print('Liste des Mots apres avoir rejouer : ',mots_joueursMLPL)
    emit('letters', {"letters": lettres_globales}, broadcast=True)
    emit('relancerMLPL', broadcast=True)

@socketio.on('redirigerTousVersAccueilMLPL')
def redirection():
    global cpt
    cpt = 0
    global lettres_choisies
    lettres_choisies = []
    global lettres_globales
    lettres_globales= []
    global mots_joueursMLPL
    mots_joueursMLPL = []
    emit('redirigerVersAccueilMLPL', broadcast=True)  

@socketio.on('viderLJMLPL')
def viderLJ():
    global noms_joueurs
    noms_joueurs = []
    print("JE VIDE LA LISTE DES JOUEURS", noms_joueurs)
    
@socketio.on('rejouerScrabble')
def rejouerScrabble():
    global joueurs_resultats
    joueurs_resultats = []
    global lettres_globales
    lettres_globales=tirernlettre(8)
    global mots_joueursScrabble
    mots_joueursScrabble = []
    print('Liste des Mots apres avoir rejouer : ',mots_joueursScrabble)
    emit('lettresPourJeu', lettres_globales, broadcast=True)
    emit('relancerScrabble', broadcast=True)

@socketio.on('redirigerTousVersAccueilScrabble')
def redirectionScrabble():
    global Scores_totales
    Scores_totales = {}
    global joueurs_resultats
    joueurs_resultats = []
    global cpt
    cpt = 0
    global lettres_choisies
    lettres_choisies = []
    global lettres_globales
    lettres_globales= []
    global mots_joueursScrabble
    mots_joueursScrabble = []
    emit('redirigerVersAccueilScrabble', broadcast=True)  

@socketio.on('viderScrabble')
def viderScrabble():
    global noms_joueurs
    noms_joueurs = []
    print("JE VIDE LA LISTE DES JOUEURS", noms_joueurs)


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



#Partie du serveur pour le compte est bon : 


noms_joueursCB = []
nb_joueurs = 2   # (la je mets 2 pour les tests car c'est embettant sinon) Nombre maximum de joueurs


@app.route('/LoginLeCompteEstBon')
def LCB():
    return render_template('loginLCB.html')


@app.route('/LeCompteEstBon/<variable>')
def game(variable):
    return render_template('LCB.html')

# Tirage des nombres
nombres_disponibles = [i for i in range(1, 11)] * 2 + [25, 50, 75, 100]
nombres_tires = random.sample(nombres_disponibles, 6)
nombre_cible = random.randint(101, 999)

# Partie pour gérer la page de connexion
@socketio.on('connectCB')
def handle_connect():
    print("je suis la")
    # Envoie la liste actuelle des joueurs au nouveau client
    emit('majJoueursCB', [{'nom': nom, 'numJoueur': i + 1} for i, nom in enumerate(noms_joueursCB)])
    emit('nombres_tires', {'nombres': nombres_tires, 'cible': nombre_cible}, broadcast=True)

@socketio.on('viderLJ')
def viderLJ():
    global noms_joueursCB
    noms_joueursCB = []
    print("JE VIDE LA LISTE DES JOUEURS", noms_joueursCB)

    
@socketio.on('entreeCB')
def handle_entreeCB(nom_joueur):
    if len(noms_joueursCB) < nb_joueurs:

        if nom_joueur not in noms_joueursCB:
            noms_joueursCB.append(nom_joueur)

            num_joueur = len(noms_joueursCB)  # Le numéro du joueur commence à 1
            emit("numeroAuJoueurCB",num_joueur)


            # Prévenir les autres joueurs
            if len(noms_joueursCB) > 1:
                emit('entreeAutreJoueurCB', {'nomJoueur': nom_joueur, 'nomsJoueurs': noms_joueursCB}, broadcast=True)

            # Si le nombre maximum de joueurs est atteint
            if len(noms_joueursCB) == nb_joueurs:
                emit('partiePrêteCB', broadcast=True)
            
            # Affichage dans le terminal
            print(f"{nom_joueur} est entré(e) dans la partie")

            # Mise à jour de l'affichage des statuts
            emit('majJoueursCB', [{'nom': nom, 'numJoueur': i + 1} for i, nom in enumerate(noms_joueursCB)], broadcast=True)
        else:
            emit('nomDejaUtiliséCB', {'message': "Ce nom est déjà utilisé."})
    else:
        emit('partiePleineCB', {'message': "La partie est déjà pleine. Vous ne pouvez pas entrer."})
        print('On regarde la :', noms_joueursCB)

scores = {}  # Pour stocker les scores des joueurs
resultats = {}  # Pour stocker les derniers résultats des joueurs



@socketio.on('valider_resultat')
def handle_validation(data):
    global scores, resultats

    joueur = data['joueur']  # Identifiant du joueur
    resultat = data['resultat']  # Résultat envoyé par le joueur

    # Stocker le résultat pour le joueur
    resultats[joueur] = resultat

    # Initialiser le score pour le joueur s'il n'existe pas
    if joueur not in scores:
        scores[joueur] = 0

    # Vérifiez si tous les joueurs ont validé leur résultat
    if len(resultats) == len(noms_joueursCB):
        # Liste des joueurs les plus proches
        gagnants = []
        for j, res in resultats.items():
            if res == nombre_cible:
                gagnants.append(j)

        if gagnants:
            # Si des joueurs ont trouvé le nombre cible
            for gagnant in gagnants:
                scores[gagnant] += 10
        else:
            # Trouver les joueurs les plus proches du nombre cible
            closest_distance = min(abs(res - nombre_cible) for res in resultats.values())
            closest_players = [j for j, res in resultats.items() if abs(res - nombre_cible) == closest_distance]

            # Ajouter 7 points à tous les joueurs ayant la même distance
            for joueur in closest_players:
                scores[joueur] += 7

        # Envoyer les scores mis à jour
        emit('scores_mis_a_jour', scores, broadcast=True)

        # Réinitialiser pour la prochaine manche
        resultats.clear()
    else:
        # Indiquer qu'on attend les autres joueurs
        emit('en_attente', {'message': "En attente des autres joueurs..."})


@socketio.on('demandeJoueurs')
def handle_demande_joueurs():
    emit('listeJoueurs', noms_joueursCB)

@socketio.on('rejouerLCB')
def handle_rejouer():
    global nombres_tires, nombre_cible
    # Tirer de nouveaux nombres et une nouvelle cible
    nombres_tires = random.sample(nombres_disponibles, 6)
    nombre_cible = random.randint(101, 999)

    # Envoyer les nouveaux nombres et la cible aux joueurs
    emit('nombres_tires', {'nombres': nombres_tires, 'cible': nombre_cible}, broadcast=True)
    
    # Indiquer qu'il faut réinitialiser les boutons
    emit('resetButtons', {}, broadcast=True)  # Nouvelle émission pour réinitialiser les boutons

    emit('partieRelancee', {'cible': nombre_cible}, broadcast=True)  # Envoie une indication que la partie a été relancée

@socketio.on('redirigerTousVersAccueilLCB')
def redirection():
    global nombres_tires, nombre_cible
    # Tirer de nouveaux nombres et une nouvelle cible
    nombres_tires = random.sample(nombres_disponibles, 6)
    nombre_cible = random.randint(101, 999)
    emit('redirigerVersAccueilLCB', broadcast=True)  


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


@socketio.on("piocheBS") #doit renvoyer un booléen #étape 1 : à l'horizontale
#étape 2 : à la verticale
def piocheBS(data):
    if data['nbTuiles'] <= len(noms_joueursBS[data['nomJoueur']]['regime']) :
        print("Une pioche a été effectué de ",data['nbTuiles']," tuiles par "+data['nomJoueur'])
        pioche = enleverNLettresRand(noms_joueursBS[data['nomJoueur']]['regime'],data['nbTuiles'])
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
def enleverNLettresRand(tab,n):
    lSup = []
    for i in range(n):
        lSup.append(tab.pop(random.randint(0, len(tab)-1)))
    return lSup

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
