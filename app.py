import os
from datetime import datetime
from flask import Flask, jsonify, request, redirect, render_template, session, url_for

app = Flask(__name__, template_folder="frontend/templates", static_folder="frontend/static")
# La clave firma la cookie de sesión (la usamos para el popup de gracias). En producción, definí SECRET_KEY.
app.secret_key = os.environ.get("SECRET_KEY", "mamma-mia-dev")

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

# Las pizzas piden tamaño; los productos "para acompañar" no
CATEGORIAS_CON_TAMANO = ["clasicas", "especiales", "casa"]
TAMANOS = ["grande", "chica", "porcion"]
LARGO_MAX = 100  # largo máximo de nombre, teléfono y dirección

def limpiar(texto):
    """Saca saltos de línea y '|' (rompen el formato de pedidos.txt) y corta el largo."""
    texto = texto.replace("\r", " ").replace("\n", " ").replace("|", " ")
    return " ".join(texto.split())[:LARGO_MAX]

@app.route("/")
def inicio():
    return render_template("index.html", pizzas=pizzas)

@app.route("/pizzas")
def ver_pizzas():
    return jsonify(pizzas)

@app.route("/pedido", methods=["POST"])
def pedido():
    # limpiar() saca espacios, saltos de línea y '|', y corta el largo
    nombre = limpiar(request.form.get("nombre", ""))
    telefono = limpiar(request.form.get("telefono", ""))
    direccion = limpiar(request.form.get("direccion", ""))
    pizza = request.form.get("pizza", "").strip()
    tamano = request.form.get("tamano", "").strip()

    # 1) Que no falte ningún dato (el tamaño se revisa más abajo, según el producto)
    if not (nombre and telefono and direccion and pizza):
        return "Faltan datos: completá todos los campos del pedido.", 400

    # 2) Que el producto exista en la carta
    producto = next((p for p in pizzas if p["nombre"] == pizza), None)
    if producto is None:
        return "Esa pizza no está en la carta.", 400

    # 3) Tamaño: obligatorio solo para pizzas; para lo demás se guarda "-"
    if producto["categoria"] in CATEGORIAS_CON_TAMANO:
        if not tamano:
            return "Falta el tamaño de la pizza.", 400
        if tamano not in TAMANOS:
            return "Ese tamaño no es válido.", 400
    else:
        tamano = "-"

    # 4) Guardar el pedido en un archivo (una línea por pedido)
    fecha = datetime.now().strftime("%Y-%m-%d %H:%M")
    linea = f"{fecha} | {nombre} | {telefono} | {direccion} | {pizza} | {tamano}\n"
    with open(os.path.join(app.root_path, "pedidos.txt"), "a", encoding="utf-8") as archivo:
        archivo.write(linea)

    print("PEDIDO NUEVO:", linea)
    # Guardamos el nombre en la sesión: el popup aparece una sola vez y nadie puede forzarlo por la URL
    session["gracias"] = nombre
    return redirect(url_for("hacer_pedido"))

@app.route("/gracias")
def gracias():
    # Jinja escapa las variables, así que el nombre no puede meter código
    return render_template("gracias.html", nombre=request.args.get("nombre", ""))


@app.route("/hacer-pedido")
def hacer_pedido():
    gracias = session.pop("gracias", None)
    return render_template("pedido.html", pizzas=pizzas, gracias=gracias)

@app.errorhandler(404)
def no_encontrada(error):
    return render_template("404.html"), 404
