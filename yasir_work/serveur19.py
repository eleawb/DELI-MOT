from flask import Flask, render_template, request
import datetime

# Tableau pour stocker les adresses IP
ips_connectes = []

app = Flask(__name__)

@app.route('/')
def deb():
    # Récupérer l'adresse IP du client
    ip_utilisateur = request.remote_addr
    
    # Ajouter l'adresse IP à la liste
    if ip_utilisateur not in ips_connectes:
        ips_connectes.append(ip_utilisateur)

    # Afficher les adresses IP des utilisateurs connectés
    print("Adresses IP des utilisateurs connectés:", ips_connectes)
    print("ET TOI TU ES ",ip_utilisateur)
    
    return render_template('index.html')

if __name__ == "__main__":
    app.run(debug=True)


@app.route('/resultat',methods = ['POST'])
def resultat():
  result = request.form
  n = result['nom']
  p = result['prenom']
  return render_template("resultat.html", nom=n, prenom=p)


@app.route('/heure')
def index():
  date = datetime.datetime.now()
  h = date.hour
  m = date.minute
  s = date.second
  return render_template("heureInd.html", heure = h, minute = m, seconde = s)

app.run(host='0.0.0.0', port=5000, debug=True)