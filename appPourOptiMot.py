from flask import Flask, render_template, jsonify, request
from flask_socketio import SocketIO, emit
import random

app = Flask(__name__)
socketio = SocketIO(app)


#client texte






#client graphique
nb_courant_joueurs = 0
noms_joueurs = []
nb_joueurs = 2  # Nombre maximum de joueurs (jpense que pour la phase 2 yaura pas de nb de joueurs
# max et que c'est juste le joueur numero 1 qui decide quand commencer la partie, comme dans tusmo !)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/2')
def index2():
    return render_template('index2.html')

@app.route('/jeu')
def jeu():
    return render_template('jeu.html')

@app.route('/jeu2/<variable>')
def jeu2(variable):
    return render_template('jeu2.html')




#Partie pour gerer le jeu
#Recupérer les mots du dictionnaire 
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

#liste des lettres, occurrence de chaque lettre en fonction de leur probabilité d'^etre tirée
lettres = ["A", "A", "A", "A", "A", "A", "A", "A", "A", "A", "B", "B", "C", "C", "D", "D", "D", "E", "E", "E", "E", "E",
        "E", "E", "E", "E", "E", "E", "E", "E", "E", "E", "E", "E", "E", "F", "F", "G", "G", "H", "H", "I", "I", "I", "I",
        "I", "I", "I", "I", "J", "K", "L", "L", "L", "L", "L", "M", "M", "M", "N", "N", "N", "N", "N", "O", "O", "O", "O", "O",
        "P", "P", "Q", "R", "R", "R", "R", "S", "S", "S", "S", "S", "S", "T", "T", "T", "T", "T", "U", "U", "U", "U", "U", "V",
        "V", "X", "Y", "Z", "Z"] #ya des erreurs dedans, ya mm pas W

lettresPourOptiMot = ["A", "A", "A", "A", "A", "B", "C", "C", "D", "D", "E", "E", "E", "E", "E",
        "E", "E", "E", "E", "F", "F", "G", "H", "I", "I", "I", "I",
        "I", "J", "K", "L", "L", "L", "M", "M", "M", "N", "N", "N", "O", "O", "O",
        "P", "P", "Q", "R", "R", "R", "S", "S", "S", "S", "T", "T", "T", "U", "U", "U", "V",
        "V", "W" ,"X", "Y", "Z"]

def genealea():
    return lettres[random.randint(0, len(lettres)-1)] 

#fonction permettant de tirer une liste de n lettre aléatoire
def tirernlettre(n):
    l = []
    for i in range(n):
        l+=genealea()
    return l

def enleverNLettres(tab,n):
    lSup = []
    for i in range(n):
        lSup.append(tab.pop(0))
    return lSup


#ici nous obtenons une liste de 8 lettres aléatoires
lettres_globales = tirernlettre(8)
#AJOUT DE YASIR
lettresPourOptiMot = tirernlettre(64) #le deck
lettres_motOpti = enleverNLettres(lettresPourOptiMot,5)
print("lettres_motOpti : ",lettres_motOpti)

@app.route('/lettresOptiM')
def moptiMot():
    return jsonify({"letters" : lettres_motOpti, "reste" : lettresPourOptiMot})
@app.route('/letters', methods=['GET'])
def get_letters():
    return jsonify({"letters": lettres_globales})

# Route pour recevoir le mot généré par le client
@app.route('/submitWord', methods=['POST'])
def submit_word():
    mot = request.json.get('word')
    #vérification de l'existence du mot dans le dico
    with open('listemotfr.txt', 'r', encoding='utf-8') as file:
        mots = file.read().splitlines()
        if mot not in mots :
            print(f"Mot '{mot}' non trouvé dans le dictionnaire.")
            return jsonify({"error" :f"Attention, {mot} n'est pas dans le dictionnaire."}), 400 #code erreur html
        else :
            print(f"Mot reçu : {mot}")
            return jsonify({"message": "Mot reçu avec succès"}), 200



#ici j'ai pu utiliser les algo de Kelian donc plus besoin de son ebauche de serveur (merci) je l'enleve du gitlab mais jle garde dans mon pc on sait jamais

def lettredansmot(lettres_globales,m):
    for v in m:
        if not (v in lettres_globales):
            return False
        else:
            i=0
            while i<(len(lettres_globales)):
                if lettres_globales[i]==v:
                    del lettres_globales[i]
                    i=len(lettres_globales)
                else:
                    i+=1
    return True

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
    return jsonify({"motOpti": res}) #pour le retourner au client





#Partie pour gerer la page de connexion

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
                emit('partiePrête' ,broadcast=True)
            
            # Affichage dans le terminal
            print(f"{nom_joueur} est entré(e) dans la partie")

            # Mise à jour de l'affichage des statuts
            emit('majJoueurs', [{'nom': nom, 'numJoueur': i + 1} for i, nom in enumerate(noms_joueurs)], broadcast=True)
        else:
            emit('nomDejaUtilisé', {'message': "Ce nom est déjà utilisé."})
    else:
        emit('partiePleine', {'message': "La partie est déjà pleine. Vous ne pouvez pas entrer."})


#cette partie a retravailler pitié j'arrive pas a la rendre fonctionnel !! je vous lègue cette tache dsl, quand qlq quitte la page ca l'enleve pas de la liste des joueurs ??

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





if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=8888)
