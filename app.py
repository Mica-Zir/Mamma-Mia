from datetime import datetime
from flask import Flask, jsonify, request, redirect, render_template, url_for
from markupsafe import escape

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
    
    # --- PARA ACOMPAÑAR ---
    {"nombre": "Fainá", "descripcion": "Porción de fainá de garbanzos", "precio": 3000, "imagen": "faina.png", "categoria": "acompanar"},
    {"nombre": "Empanada de carne", "descripcion": "Carne cortada a cuchillo, cebolla y huevo", "precio": 2800, "imagen": "empanada-carne.png", "categoria": "acompanar"},
    {"nombre": "Empanada de jamón y queso", "descripcion": "Jamón cocido y muzzarella", "precio": 2800, "imagen": "empanada-jamon-queso.png", "categoria": "acompanar"},
    {"nombre": "Empanada de humita", "descripcion": "Choclo cremoso y cebolla de verdeo", "precio": 2800, "imagen": "empanada-humita.png", "categoria": "acompanar"},
    {"nombre": "Gaseosa 1,5 L", "descripcion": "Línea cola, naranja o lima limón", "precio": 8000, "imagen": "gaseosa.png", "categoria": "acompanar"},
    {"nombre": "Cerveza 1 L", "descripcion": "Rubia, bien fría", "precio": 6000, "imagen": "cerveza.png", "categoria": "acompanar"},
    {"nombre": "Agua mineral", "descripcion": "Botella de 500 ml, con o sin gas", "precio": 2000, "imagen": "agua.png", "categoria": "acompanar"},
]

TAMANOS = ["grande", "chica", "porcion"]
    
@app.route("/")
def inicio():
    return render_template("index.html", pizzas=pizzas)

@app.route("/pizzas")
def ver_pizzas():
    return jsonify(pizzas)

@app.route("/pedido", methods=["POST"])
def pedido():
    # strip() borra los espacios de los costados
    nombre = request.form.get("nombre", "").strip()
    telefono = request.form.get("telefono", "").strip()
    direccion = request.form.get("direccion", "").strip()
    pizza = request.form.get("pizza", "").strip()
    tamano = request.form.get("tamano", "").strip()

    # 1) Que no falte ningún dato
    if not (nombre and telefono and direccion and pizza and tamano):
        return "Faltan datos: completá todos los campos del pedido.", 400

    # 2) Que la pizza exista en la carta
    nombres_validos = [p["nombre"] for p in pizzas]
    if pizza not in nombres_validos:
        return "Esa pizza no está en la carta.", 400

    # 3) Que el tamaño sea uno de los válidos
    if tamano not in TAMANOS:
        return "Ese tamaño no es válido.", 400

    # 4) Guardar el pedido en un archivo (una línea por pedido)
    fecha = datetime.now().strftime("%Y-%m-%d %H:%M")
    linea = f"{fecha} | {nombre} | {telefono} | {direccion} | {pizza} | {tamano}\n"
    with open("pedidos.txt", "a", encoding="utf-8") as archivo:
        archivo.write(linea)

    print("PEDIDO NUEVO:", linea)
    return redirect(url_for("hacer_pedido", gracias=nombre))

@app.route("/gracias")
def gracias():
    nombre = request.args.get("nombre", "")
    # escape() evita que alguien meta código raro en el nombre
    return f"¡Gracias por tu pedido, {escape(nombre)}!"


@app.route("/hacer-pedido")
def hacer_pedido():
    return render_template("pedido.html", pizzas=pizzas, gracias=request.args.get("gracias"))
