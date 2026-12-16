from flask import Flask, jsonify, request, redirect, render_template

app = Flask(__name__)
#Debemos cambiar app = flash por= (app = Flask(__name__, template_folder="frontend/templates", static_folder="frontend/static"))

pizzas = [
    {"nombre": "Muzzarella", "descripcion": "Muzzarella y tomate", "precio": 0, "imagen": "muzzarella.png", "categoria": "clasicas"},
    {"nombre": "Fugazzeta", "descripcion": "Cebolla y muzzarella", "precio": 0, "imagen": "fugazzeta.png", "categoria": "clasicas"},
    {"nombre": "Margherita", "descripcion": "Tomate, mozzarella y albahaca", "precio": 0, "imagen": "margherita.png", "categoria": "clasicas"},
]

@app.route("/")
def inicio():
    return "Hola Mamma Mia"

@app.route("/pizzas")
def ver_pizzas():
    return jsonify(pizzas)

@app.route("/pedido", methods=["POST"])
def pedido():
    nombre = request.form.get("nombre")
    telefono = request.form.get("telefono")
    direccion = request.form.get("direccion")
    pizza = request.form.get("pizza")
    tamano = request.form.get("tamano")
    print("PEDIDO NUEVO:", nombre, telefono, direccion, pizza, tamano)
    return redirect("/gracias")

@app.route("/gracias")
def gracias():
    return "¡Gracias por tu pedido!"