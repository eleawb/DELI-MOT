from flask import Flask, render_template, jsonify, request
from flask_socketio import SocketIO, emit
import random

app = Flask(__name__)
socketio = SocketIO(app)

noms_joueurs = []
nb_joueurs = 4  # Nombre maximum de joueurs

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/jeu')
def jeu():
    return render_template('jeu.html')

@socketio.on('connect')
def handle_connect():
    # Envoie la liste actuelle des joueurs au nouveau client
    emit('majJoueurs', [{'nom': nom, 'numJoueur': i + 1} for i, nom in enumerate(noms_joueurs)])

@socketio.on('entree')
def handle_entree(nom_joueur):
    if len(noms_joueurs) < nb_joueurs:
        if nom_joueur not in noms_joueurs:
            noms_joueurs.append(nom_joueur)

            num_joueur = len(noms_joueurs)  # Le numéro du joueur commence à 1

            # Envoie les informations au joueur lui-même
            emit('entree', {'nomJoueur': nom_joueur, 'numJoueur': num_joueur, 'nomsJoueurs': noms_joueurs})

            # Prévenir les autres joueurs
            if len(noms_joueurs) > 1:
                emit('entreeAutreJoueur', {'nomJoueur': nom_joueur, 'nomsJoueurs': noms_joueurs}, broadcast=True)

            # Si le nombre maximum de joueurs est atteint
            if len(noms_joueurs) == nb_joueurs:
                emit('partiePrête', {'message': "La partie peut commencer!"}, broadcast=True)
        else:
            emit('nomDejaUtilisé', {'message': "Ce nom est déjà utilisé."})
    else:
        emit('partiePleine', {'message': "La partie est déjà pleine. Vous ne pouvez pas entrer."})

@socketio.on('disconnect')
def handle_disconnect():
    # Utilisation de socket pour obtenir le nom du joueur
    nom_joueur = request.sid
    if nom_joueur in noms_joueurs:
        noms_joueurs.remove(nom_joueur)

        # Mise à jour des numéros de joueurs pour ceux qui restent
        emit('majJoueurs', [{'nom': nom, 'numJoueur': i + 1} for i, nom in enumerate(noms_joueurs)], broadcast=True)

        # Prévenir tous les joueurs que quelqu'un a quitté
        emit('sortieJoueur', {'nomJoueur': nom_joueur, 'nomsJoueurs': noms_joueurs}, broadcast=True)

@socketio.on('nom')
def handle_nom(nom):
    request.nomJoueur = nom  # Stockage du nom du joueur dans l'objet request

# Route pour envoyer des lettres aléatoires
@app.route('/letters', methods=['GET'])
def get_letters():
    lettres = random.choices("abcdefghijklmnopqrstuvwxyz", k=10)
    return jsonify({"letters": lettres})

# Route pour recevoir le mot généré par le client
@app.route('/submitWord', methods=['POST'])
def submit_word():
    mot = request.json.get('word')
    print(f"Mot reçu : {mot}")
    return jsonify({"message": "Mot reçu avec succès"})

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=8888)
