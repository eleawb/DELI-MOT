from flask import Flask, render_template, jsonify, request
from flask_socketio import SocketIO, emit
import random

app = Flask(__name__)
socketio = SocketIO(app)

#client texte

#client graphique
noms_joueurs = []
nb_joueurs = 2   # (la je mets 2 pour les tests car c'est chiant sinon) Nombre maximum de joueurs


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

@app.route('/jeu2')
def jeu2():
    return render_template('jeu2.html')

# Partie pour gérer le jeu
with open('listemotfr.txt', 'r', encoding='utf-8') as file:
    limots = [line.strip() for line in file]

# Liste des lettres, occurrence de chaque lettre en fonction de leur probabilité d'être tirée
lettres = ["A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "B", "B", "C", "C", "D", "D", "D", "E", "E", "E", "E", "E",
        "E", "E", "E", "E", "E", "E", "E", "E", "E", "E", "E", "E", "E", "E", "E", "F", "F", "G", "G", "H", "H", "I", "I", "I", "I",
        "I", "I", "I", "I", "J", "K", "L", "L", "L", "L", "L", "M", "M", "M", "N", "N", "N", "N", "N", "O", "O", "O", "O", "O",
        "P", "P", "Q", "R", "R", "R", "R", "S", "S", "S", "S", "S", "S", "T", "T", "T", "T", "T", "U", "U", "U", "U", "U", "V",
        "V", "X", "Y", "Z", "Z"]

def genealea():
    return lettres[random.randint(0, len(lettres)-1)] 

# Fonction permettant de tirer une liste de n lettres aléatoires
def tirernlettre(n):
    l = []
    for i in range(n):
        l += genealea()
    return l

# Ici nous obtenons une liste de 8 lettres aléatoires
lettres_globales = tirernlettre(8)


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




if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=8888)
