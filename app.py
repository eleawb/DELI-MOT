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




# Ici nous obtenons une liste de 8 lettres aléatoires
lettres_globales = tirernlettre(8)

# Route pour servir les fichiers statiques depuis le dossier templates
@app.route('/templates/<filename>')
def serve_file(filename):
    return send_from_directory('templates', filename)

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
            mots_joueurs.append({"mot": mot, "joueur": nom_joueur})
            print(f"Liste des mots : {mots_joueurs}")
            
            if len(mots_joueurs) == 2:
            # Émettre un événement pour informer tous les clients que la liste a changé
                socketio.emit('wordSubmitted', {'mots_joueurs': mots_joueurs})
                
                return jsonify({"message": "Mot reçu avec succès"}), 200
            
            else:
                return jsonify({"message": "Mot reçu avec succès"}), 200


@app.route('/getWords', methods=['GET'])
def get_words():
    return jsonify({"mots_joueurs": mots_joueurs}), 200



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

@socketio.on('rejouer')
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









if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=8888)
