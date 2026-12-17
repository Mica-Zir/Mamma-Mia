from flask import Flask, jsonify, request, redirect, render_template

app = Flask(__name__, template_folder="frontend/templates", static_folder="frontend/static")

pizzas = [
    {"nombre": "Muzzarella", "descripcion": "Muzzarella y tomate", "precio": 20.000, "imagen": "muzzarella.png", "categoria": "clasicas"},
    {"nombre": "Fugazzeta", "descripcion": "Cebolla y muzzarella", "precio": 22.500, "imagen": "fugazzeta.png", "categoria": "clasicas"},
    {"nombre": "Margherita", "descripcion": "Tomate, mozzarella y albahaca", "precio": 26.700, "imagen": "margherita.png", "categoria": "clasicas"},
    {"nombre": "Cuatro quesos", "descripcion": "Muzzarella, provolone, roquefort y parmesano", "precio": 30.000, "imagen": "cuatro-quesos.png", "categoria": "especiales"},
    {"nombre": "Roquefort", "descripcion": "Muzzarella y roquefort", "precio": 32.500, "imagen": "roquefort.png", "categoria": "especiales"},
    {"nombre": "Rúcula y crudo", "descripcion": "Muzzarella, rúcula, jamón crudo y parmesano", "precio": 35.000, "imagen": "rucula-y-crudo.png", "categoria": "especiales"},
]
    
@app.route("/")
def inicio():
    return render_template("index.html", pizzas=pizzas)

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