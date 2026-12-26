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

MAX_CANTIDAD = 20   # máximo de unidades por producto
MAX_RENGLONES = 15  # máximo de renglones distintos en un pedido

def nombre_valido(nombre):
    """Solo letras (con tildes y ñ), espacios, apóstrofe, punto y guion. Mínimo 2 letras."""
    return sum(c.isalpha() for c in nombre) >= 2 and all(c.isalpha() or c in " '.-" for c in nombre)

def telefono_valido(telefono):
    """Solo números (se permiten espacios, +, guion y paréntesis). Entre 6 y 15 números."""
    digitos = [c for c in telefono if c in "0123456789"]
    return 6 <= len(digitos) <= 15 and all(c in "0123456789 +-()" for c in telefono)

def direccion_valida(direccion):
    """Tiene que tener al menos una letra (la calle); los números solos no alcanzan."""
    return any(c.isalpha() for c in direccion) and all(c.isalnum() or c in " .,#-/°º'" for c in direccion)

@app.template_filter("pesos")
def pesos(numero):
    """18000 -> 18.000 (se usa en los templates: {{ total|pesos }})"""
    return "{:,}".format(numero).replace(",", ".")

def armar_carrito():
    """Convierte lo guardado en la sesión en renglones con su subtotal (ignora lo que no sea válido)."""
    renglones = []
    for n, item in enumerate(session.get("carrito", [])):
        producto = next((p for p in pizzas if p["nombre"] == item.get("pizza")), None)
        if producto is None:
            continue
        renglones.append({
            "n": n,
            "pizza": producto["nombre"],
            "tamano": item.get("tamano", "-"),
            "cantidad": item.get("cantidad", 1),
            "subtotal": producto["precio"] * item.get("cantidad", 1),
        })
    return renglones
@app.route("/")
def inicio():
    return render_template("index.html", pizzas=pizzas)

@app.route("/pizzas")
def ver_pizzas():
    return jsonify(pizzas)

@app.route("/agregar", methods=["POST"])
def agregar():
    """Suma un producto al pedido (que queda guardado en la sesión) y vuelve a la página."""
    pizza = request.form.get("pizza", "").strip()
    tamano = request.form.get("tamano", "").strip()
    try:
        cantidad = int(request.form.get("cantidad", "1"))
    except ValueError:
        return "La cantidad no es válida.", 400
    if not 1 <= cantidad <= MAX_CANTIDAD:
        return f"La cantidad tiene que ser entre 1 y {MAX_CANTIDAD}.", 400

    # 1) Que el producto exista en la carta
    producto = next((p for p in pizzas if p["nombre"] == pizza), None)
    if producto is None:
        return "Esa pizza no está en la carta.", 400

    # 2) Tamaño: obligatorio solo para pizzas; para lo demás se guarda "-"
    if producto["categoria"] in CATEGORIAS_CON_TAMANO:
        if not tamano:
            return "Falta el tamaño de la pizza.", 400
        if tamano not in TAMANOS:
            return "Ese tamaño no es válido.", 400
    else:
        tamano = "-"

    # 3) Si ya estaba (mismo producto y tamaño) se suma la cantidad; si no, es un renglón nuevo
    carrito = session.get("carrito", [])
    for item in carrito:
        if item["pizza"] == pizza and item["tamano"] == tamano:
            item["cantidad"] = min(item["cantidad"] + cantidad, MAX_CANTIDAD)
            break
    else:
        if len(carrito) >= MAX_RENGLONES:
            return "El pedido tiene demasiados productos distintos.", 400
        carrito.append({"pizza": pizza, "tamano": tamano, "cantidad": cantidad})
    session["carrito"] = carrito
    return redirect(url_for("hacer_pedido"))

@app.route("/quitar/<int:n>", methods=["POST"])
def quitar(n):
    carrito = session.get("carrito", [])
    if 0 <= n < len(carrito):
        carrito.pop(n)
        session["carrito"] = carrito
    return redirect(url_for("hacer_pedido"))

@app.route("/pedido", methods=["POST"])
def pedido():
    # limpiar() saca espacios, saltos de línea y '|', y corta el largo
    nombre = limpiar(request.form.get("nombre", ""))
    telefono = limpiar(request.form.get("telefono", ""))
    direccion = limpiar(request.form.get("direccion", ""))

    carrito = armar_carrito()
    if not carrito:
        return "Tu pedido está vacío: agregá al menos un producto.", 400
    if not (nombre and telefono and direccion):
        return "Faltan datos: completá todos los campos del pedido.", 400
    if not nombre_valido(nombre):
        return "El nombre solo puede tener letras.", 400
    if not telefono_valido(telefono):
        return "El teléfono solo puede tener números (entre 6 y 15).", 400
    if not direccion_valida(direccion):
        return "La dirección tiene que incluir la calle (no alcanza con números).", 400

    # Guardar el pedido en un archivo (una línea por producto, todas con la misma fecha y datos)
    fecha = datetime.now().strftime("%Y-%m-%d %H:%M")
    with open(os.path.join(app.root_path, "pedidos.txt"), "a", encoding="utf-8") as archivo:
        for r in carrito:
            linea = f"{fecha} | {nombre} | {telefono} | {direccion} | {r['pizza']} | {r['tamano']} | {r['cantidad']}\n"
            archivo.write(linea)
            print("PEDIDO NUEVO:", linea)

    # Vaciamos el pedido y guardamos el nombre en la sesión: el popup aparece una sola vez
    session.pop("carrito", None)
    session["gracias"] = nombre
    return redirect(url_for("hacer_pedido"))


@app.route("/hacer-pedido")
def hacer_pedido():
    gracias = session.pop("gracias", None)
    carrito = armar_carrito()
    total = sum(r["subtotal"] for r in carrito)
    return render_template("pedido.html", pizzas=pizzas, gracias=gracias, carrito=carrito, total=total)

@app.errorhandler(404)
def no_encontrada(error):
    return render_template("404.html"), 404
