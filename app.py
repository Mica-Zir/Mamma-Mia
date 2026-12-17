from flask import Flask, jsonify, request, redirect, render_template

app = Flask(__name__, template_folder="frontend/templates", static_folder="frontend/static")

pizzas = [
    # --- CLÁSICAS ---
    {"nombre": "Muzzarella", "descripcion": "Salsa de tomate, muzzarella y aceitunas", "precio": 18000, "imagen": "muzzarella.png", "categoria": "clasicas"},
    {"nombre": "Muzzarella y morrón", "descripcion": "Muzzarella, salsa de tomate y morrones", "precio": 22000, "imagen": "muzzarella-morron.png", "categoria": "clasicas"},
    {"nombre": "Muzzarella y jamón", "descripcion": "Salsa de tomate, muzzarella y jamón cocido", "precio": 24000, "imagen": "muzzarella-jamon.png", "categoria": "clasicas"},
    {"nombre": "Jamón y morrón", "descripcion": "Salsa de tomate, muzzarella, jamón cocido y morrones", "precio": 28000, "imagen": "jamon-morron.png", "categoria": "clasicas"},
    {"nombre": "Fugazzeta", "descripcion": "Cebolla, muzzarella y parmesano", "precio": 22000, "imagen": "fugazzeta.png", "categoria": "clasicas"},
    {"nombre": "Napolitana", "descripcion": "Salsa de tomate, muzzarella, rodajas de tomate y ajo", "precio": 25000, "imagen": "napolitana.png", "categoria": "clasicas"},
    {"nombre": "Calabresa", "descripcion": "Muzzarella, longaniza calabresa y aceitunas", "precio": 26000, "imagen": "calabresa.png", "categoria": "clasicas"},
    {"nombre": "Tomate y anchoa", "descripcion": "Salsa de tomate, anchoas y orégano", "precio": 20000, "imagen": "tomate-anchoa.png", "categoria": "clasicas"},

    # --- ESPECIALES ---
    {"nombre": "Cuatro quesos", "descripcion": "Muzzarella, provolone, roquefort y parmesano", "precio": 30000, "imagen": "cuatro-quesos.png", "categoria": "especiales"},
    {"nombre": "Roquefort", "descripcion": "Muzzarella, roquefort y nueces", "precio": 32000, "imagen": "roquefort.png", "categoria": "especiales"},
    {"nombre": "Provolone", "descripcion": "Muzzarella, provolone y orégano", "precio": 30000, "imagen": "provolone.png", "categoria": "especiales"},
    {"nombre": "Rúcula y crudo", "descripcion": "Muzzarella, rúcula, jamón crudo y parmesano", "precio": 35000, "imagen": "rucula-y-crudo.png", "categoria": "especiales"},
    {"nombre": "Palmitos", "descripcion": "Muzzarella, palmitos y salsa golf", "precio": 29000, "imagen": "palmitos.png", "categoria": "especiales"},
    {"nombre": "Hongos", "descripcion": "Muzzarella, champiñones salteados y ajo", "precio": 29000, "imagen": "hongos.png", "categoria": "especiales"},
    {"nombre": "Panceta", "descripcion": "Muzzarella, panceta ahumada y aceitunas negras", "precio": 28000, "imagen": "panceta.png", "categoria": "especiales"},
    {"nombre": "Espinaca", "descripcion": "Muzzarella, espinaca salteada, salsa blanca y parmesano", "precio": 31000, "imagen": "espinaca.png", "categoria": "especiales"},

    # --- DE LA CASA ---
    {"nombre": "Margherita", "descripcion": "Tomate, muzzarella y albahaca fresca", "precio": 27000, "imagen": "margherita.png", "categoria": "casa"},
    {"nombre": "Caprese", "descripcion": "Muzzarella, rodajas de tomate, aceitunas negras y albahaca", "precio": 28000, "imagen": "caprese.png", "categoria": "casa"},
    {"nombre": "Pepperoni", "descripcion": "Muzzarella y rodajas de pepperoni", "precio": 30000, "imagen": "pepperoni.png", "categoria": "casa"},
    {"nombre": "Diavola", "descripcion": "Muzzarella, salame picante y ají", "precio": 30000, "imagen": "diavola.png", "categoria": "casa"},
    {"nombre": "Fugazza rellena", "descripcion": "Fugazza rellena de muzzarella, cebolla y parmesano", "precio": 38000, "imagen": "fugazza-rellena.png", "categoria": "casa"},
    {"nombre": "Braseada", "descripcion": "Muzzarella, carne braseada y morrón asado", "precio": 34000, "imagen": "braseada.png", "categoria": "casa"},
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