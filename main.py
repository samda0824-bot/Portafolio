from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Configurar la base de datos (usa SQLite para ejemplo)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///data.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Página principal: soporta GET y POST
@app.route('/', methods=['GET', 'POST'])
def index():
    # Valores por defecto
    button_python = False
    button_discord = False
    button_html = False
    button_db = False

    if request.method == 'POST':
        if 'button_python' in request.form:
            button_python = True
        elif 'button_discord' in request.form:
            button_discord = True
        elif 'button_html' in request.form:
            button_html = True
        elif 'button_db' in request.form:
            button_db = True

    return render_template(
        'index.html',
        button_python=button_python,
        button_discord=button_discord,
        button_html=button_html,
        button_db=button_db
    )

class Card(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(100), nullable=False)
    survey = db.Column(db.String(100), nullable=False)

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
