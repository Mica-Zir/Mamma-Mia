# Mamma-Mia
# Mamma Mia Pizza 🍕

Web interactiva de una pizzería, hecha para ir a juego con un bot de automatización en n8n.
Proyecto de aprendizaje en equipo, pensado también como pieza de portfolio.

## Equipo

- **Mica**: front (HTML, CSS y JavaScript con GSAP para la animación).
- **Franco**: back (Python con Flask).

## Tecnologías

- Python 3 y Flask (servidor y rutas)
- HTML y CSS (plantillas Jinja)
- JavaScript con GSAP y ScrollTrigger (animación de la escena del horno)
- n8n (automatización del pedido, todavía sin conectar)

## Cómo correr el proyecto

Requisitos: Python 3 y Git.

```
git clone https://github.com/Mica-Zir/Mamma-Mia.git
cd Mamma-Mia
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
flask --debug run
```

Después abrí `http://127.0.0.1:5000` en el navegador.

Cuando el entorno virtual está activo, la terminal muestra `(venv)` al principio de la línea.

## Estructura

```
Mamma-Mia/
├── app.py                    # servidor Flask: rutas y datos
├── requirements.txt          # dependencias de Python
├── frontend/
│   ├── templates/
│   │   ├── index.html        # la página de la carta (plantilla Jinja)
│   │   ├── pedido.html       # formulario del pedido
│   │   ├── gracias.html      # agradecimiento después del pedido
│   │   └── 404.html          # página para URLs que no existen
│   └── static/
│       ├── styles.css        # estilos
│       ├── js/hero.js        # animación con GSAP
│       └── img/              # imágenes (logo, Mamma, horno, pizzas)
└── pedidos.txt               # se crea solo al recibir pedidos (no se sube a GitHub)
```

## Rutas

| Ruta | Método | Qué hace |
|------|--------|----------|
| `/` | GET | Muestra la web, con la carta armada desde los datos del back |
| `/pizzas` | GET | Devuelve la lista de pizzas en formato JSON |
| `/hacer-pedido` | GET | Muestra el formulario del pedido (y el popup de gracias si acaba de pedir) |
| `/pedido` | POST | Recibe el formulario, valida, guarda el pedido y redirige a `/hacer-pedido` |
| `/gracias` | GET | Muestra el agradecimiento con el nombre de quien pidió (`?nombre=...`) |

## Datos

### Pizza

Cada pizza de la lista `pizzas` en `app.py` tiene estos campos:

| Campo | Tipo | Ejemplo |
|-------|------|---------|
| `nombre` | texto | `"Muzzarella"` |
| `descripcion` | texto | `"Salsa de tomate, muzzarella y aceitunas"` |
| `precio` | número entero (pesos) | `18000` |
| `imagen` | texto (nombre de archivo) | `"muzzarella.png"` |
| `categoria` | texto | `"clasicas"` |

Categorías en uso: `clasicas`, `especiales` y `casa`.
La categoría `acompanar` (fainá, empanadas, bebidas) queda reservada para más adelante.

### Formulario de pedido

El formulario envía estos campos a `POST /pedido`:

| Campo | Qué es | Validación |
|-------|--------|------------|
| `nombre` | nombre del cliente | obligatorio |
| `telefono` | teléfono | obligatorio |
| `direccion` | dirección de entrega | obligatorio |
| `pizza` | nombre de una pizza de la carta | obligatorio, tiene que existir |
| `tamano` | tamaño | obligatorio: `grande`, `chica` o `porcion` |

Si falta un dato o es inválido, el servidor responde con un mensaje de error (código 400) y no guarda nada.
Si está todo bien, agrega una línea a `pedidos.txt` y redirige a `/gracias`.

## Estado del proyecto

- [x] Servidor Flask con rutas
- [x] Carta en 3 columnas armada desde el back
- [x] Pedido con validación y guardado
- [x] Animación de la escena del horno
- [ ] Sucursales
- [ ] Botón "Hablale a Mamma!"
- [ ] Conexión del pedido con n8n (Webhook)
- [ ] Chatbot

## Flujo de trabajo en Git

Cada tarea se hace en una rama nueva, se sube y se abre un Pull Request para que el otro integrante lo revise antes de mergear a `main`.