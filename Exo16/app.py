# Exo 16 : mini-application CRUD (TP slides 48-49)
import json
from flask import Flask, render_template, request, redirect
from flaskext.mysql import MySQL  # connecteur (cours slide 98)

app = Flask(__name__)
mysql = MySQL()  # instance du connecteur (cours slide 99)

# Configuration (cours slides 101-102)
app.config['MYSQL_DATABASE_HOST'] = 'localhost'
app.config['MYSQL_DATABASE_PORT'] = 3306
app.config['MYSQL_DATABASE_USER'] = 'root'
app.config['MYSQL_DATABASE_PASSWORD'] = 'pass_root'
app.config['MYSQL_DATABASE_DB'] = 'db_persons'
mysql.init_app(app)  # initialisation (cours slide 100)

# Accueil : liste et total des points (cours slides 103-105, TP slide 48)
@app.route('/')
def index():
    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM person")
    data = cursor.fetchall()
    cursor.close()
    total = sum(p[3] or 0 for p in data)
    return render_template('index.html', data=data, total=total)

# Affiche le formulaire d'ajout (cours slide 107)
@app.route('/formAdd')
def formAdd():
    return render_template('formAdd.html')

# Insertion (cours slides 108-110)
@app.route('/addPerson', methods=["POST"])
def doAddPerson():
    # Données du formulaire
    nom = request.form['valNom']
    prenom = request.form['valPrenom']
    points = request.form['valPoints']
    conn = mysql.connect()
    cursor = conn.cursor()
    # Nouvel id = dernier id + 1 (1 si la table est vide)
    cursor.execute("SELECT max(id) FROM person")
    max_ID = cursor.fetchall()[0][0]
    new_ID = (max_ID or 0) + 1
    cursor.execute("INSERT INTO person VALUES (%s, %s, %s, %s)",
                   (new_ID, nom, prenom, points))
    conn.commit()  # valide l'insertion
    cursor.close()
    return redirect('/')

# Affiche le formulaire de mise à jour (cours slide 111)
@app.route('/formUpdate')
def formUpdate():
    return render_template('formUpdate.html')

# Mise à jour (cours slide 111)
@app.route('/updatePerson', methods=["POST"])
def doUpdatePerson():
    id = request.form['valId']
    nom = request.form['valNom']
    prenom = request.form['valPrenom']
    points = request.form['valPoints']
    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("UPDATE person SET nom=%s, prenom=%s, points=%s WHERE id=%s",
                   (nom, prenom, points, id))
    conn.commit()
    cursor.close()
    return redirect('/')

# Affiche le formulaire de suppression (cours slide 111)
@app.route('/formDelete')
def formDelete():
    return render_template('formDelete.html')

# Suppression (cours slide 111)
@app.route('/deletePerson', methods=["POST"])
def deletePerson():
    id = request.form['valId']
    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM person WHERE id=%s", (id,))
    conn.commit()
    cursor.close()
    return redirect('/')

# Contenu de la table en JSON (TP slide 49)
@app.route('/dataJson')
def dataJson():
    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM person")
    keys = ('id', 'nom', 'prenom', 'points')
    data = [dict(zip(keys, p)) for p in cursor.fetchall()]
    cursor.close()
    return render_template('dataJson.html', data=json.dumps(data, indent=2))

# Lancement sur le port 5000 (TP slide 32)
if __name__ == '__main__':
    app.run(port=5000)
