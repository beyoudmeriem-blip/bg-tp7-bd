# TP7 : application CRUD Flask + MySQL (TP slides 48-49)
import json
from flask import Flask, render_template, request, redirect
from flaskext.mysql import MySQL  # connecteur (cours slide 98)

app = Flask(__name__)
mysql = MySQL()  # sinstance du connecteur (cours slide 99)

# Configuration de la connexion (cours slides 101-102)
app.config['MYSQL_DATABASE_HOST'] = 'localhost'
app.config['MYSQL_DATABASE_PORT'] = 3306
app.config['MYSQL_DATABASE_USER'] = 'root'
app.config['MYSQL_DATABASE_PASSWORD'] = 'pass_root'
app.config['MYSQL_DATABASE_DB'] = 'db_persons'
mysql.init_app(app)  # initialisation (cours slide 100)

# Exécute une requête SQL et retourne le résultat
def executer(sql, params=()):
    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute(sql, params)
    data = cursor.fetchall()
    conn.commit()  # valide les modifications
    cursor.close()
    conn.close()
    return data

# Accueil : liste des personnes (TP slide 44)
@app.route('/')
def index():
    data = executer("SELECT * FROM person")
    total = sum(p[3] or 0 for p in data)  # total des points (TP slide 48)
    return render_template('index.html', data=data, total=total)

# Formulaire d'ajout (TP slide 32)
@app.route('/formAdd')
def formAdd():
    return render_template('formAdd.html')

# Formulaire de mise à jour (TP slide 36)
@app.route('/formUpdate')
def formUpdate():
    return render_template('formUpdate.html')

# Formulaire de suppression (TP slide 40)
@app.route('/formDelete')
def formDelete():
    return render_template('formDelete.html')

# Insertion (TP slide 33)
@app.route('/addPerson', methods=['POST'])
def addPerson():
    # Nouvel id = plus grand id + 1
    new_id = executer("SELECT COALESCE(MAX(id), 0) + 1 FROM person")[0][0]
    executer("INSERT INTO person VALUES (%s, %s, %s, %s)",
             (new_id, request.form['valNom'], request.form['valPrenom'],
              request.form['valPoints']))
    return redirect('/')

# Mise à jour (TP slide 37)
@app.route('/updatePerson', methods=['POST'])
def updatePerson():
    executer("UPDATE person SET nom=%s, prenom=%s, points=%s WHERE id=%s",
             (request.form['valNom'], request.form['valPrenom'],
              request.form['valPoints'], request.form['valId']))
    return redirect('/')

# Suppression (TP slide 41)
@app.route('/deletePerson', methods=['POST'])
def deletePerson():
    executer("DELETE FROM person WHERE id=%s", (request.form['valId'],))
    return redirect('/')

# Affichage JSON (TP slide 49)
@app.route('/dataJson')
def dataJson():
    cles = ('id', 'nom', 'prenom', 'points')
    data = [dict(zip(cles, p)) for p in executer("SELECT * FROM person")]
    return render_template('dataJson.html', data=json.dumps(data, indent=2))

# Lancement sur le port 5000 (TP slide 32)
if __name__ == '__main__':
    app.run(port=5000, debug=True)