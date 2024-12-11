from flask import Flask, request, jsonify, send_from_directory
import random

app = Flask(__name__, static_folder='static')


# Route principale pour accéder au client HTML
@app.route('/')
def home():
    return send_from_directory('static', 'index.html')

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
