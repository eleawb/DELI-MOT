from flask import Flask, request, jsonify, send_from_directory, render_template
import random
import datetime
import socketio

ips_connectes = []

app = Flask(__name__, static_folder='static')

sio = socketio.Server(cors_allowed_origins="*")
app.wsgi_app = socketio.WSGIApp(sio, app.wsgi_app)



#ca c'est en cours de travail donc tkt
#lorsqu'un client se connecte:
@sio.event
def connection(sid, environ):
    print(f"Client {sid} connecté")

# Route principale pour accéder au client HTML
@app.route('/')
def home():
    date = datetime.datetime.now()
    h = date.hour
    m = date.minute
    s = date.second
    ip_utilisateur = request.remote_addr
    if ip_utilisateur not in ips_connectes:
        ips_connectes.append(ip_utilisateur)
    print("Adresses IP des utilisateurs connectés:", ips_connectes)
    print("ET TOI TU ES ",ip_utilisateur)
    return render_template("index.html", heure = h, minute = m, seconde = s,adIP = ip_utilisateur)

@app.route('/')
def route():
    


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
    app.run(host='0.0.0.0', port=8000)
