from flask import Flask, jsonify

app = Flask(__name__)

pizzas = [
    {"nombre": "Muzzarella", "descripcion": "Muzzarella y tomate", "precio": 0, "imagen": "muzzarella.png"},
    {"nombre": "Fugazzeta", "descripcion": "Cebolla y muzzarella", "precio": 0, "imagen": "fugazzeta.png"},
    {"nombre": "Margherita", "descripcion": "Tomate, mozzarella y albahaca", "precio": 0, "imagen": "margherita.png"},
]

@app.route("/")
def inicio():
    return "Hola Mamma Mia"

@app.route("/pizzas")
def ver_pizzas():
    return jsonify(pizzas)