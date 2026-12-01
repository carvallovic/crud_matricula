from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient

app = Flask(__name__)

# Conexión MongoDB
client = MongoClient("mongodb+srv://vicarvallo_db_user:Demian260714@cluster0.sib9rg5.mongodb.net/")
db = client["Colegio"]
collection = db["Matriculas"]


@app.template_filter('pesos')
def pesos(monto):
    monto_formateado = f'{float(monto):,.2f}'
    entero, decimales = monto_formateado.split('.')
    entero = entero.replace(',', '.')
    return f'${entero}' if decimales == '00' else f'${entero},{decimales}'


@app.route('/')
def home():
    Matriculas = list(collection.find())
    return render_template('index.html', Matriculas=Matriculas)

@app.route('/add', methods=['GET', 'POST'])
def add_registration():
    if request.method == 'POST':
        ultima_matricula = collection.find_one(
            {'id_matricula': {'$exists': True}},
            sort=[('id_matricula', -1)]
        )
        id_matricula = ultima_matricula['id_matricula'] + 1 if ultima_matricula else 1

        collection.insert_one({
            'id_matricula': id_matricula,
            'nombre_estudiante': request.form['nombre_estudiante'],
            'periodo': int(request.form['periodo']),
            'fecha_matricula': datetime.strptime(request.form['fecha_matricula'], '%Y-%m-%d'),
            'estado': request.form['estado'],
            'monto_arancel': float(request.form['monto_arancel'].replace('$', '').replace('.', '').replace(',', '.')) if request.form['monto_arancel'] else None,
            'observacion': request.form['observacion']
        })
        return redirect(url_for('home'))
    return render_template('add_registration.html')

@app.route('/update/<id>', methods=['GET', 'POST'])
def update_registration(id):
    id_matricula = int(id)
    matricula = collection.find_one({'id_matricula': id_matricula})
    if request.method == 'POST':
        collection.update_one({'id_matricula': id_matricula}, {'$set': {
            'nombre_estudiante': request.form['nombre_estudiante'],
            'periodo': int(request.form['periodo']),
            'fecha_matricula': datetime.strptime(request.form['fecha_matricula'], '%Y-%m-%d'),
            'estado': request.form['estado'],
            'monto_arancel': float(request.form['monto_arancel'].replace('$', '').replace('.', '').replace(',', '.')) if request.form['monto_arancel'] else None,
            'observacion': request.form['observacion']
        }})
        return redirect(url_for('home'))
    return render_template('update_registration.html', matricula=matricula)

@app.route('/delete/<id>')
def delete_registration(id):
    collection.delete_one({'id_matricula': int(id)})
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)
