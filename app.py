import os
from flask import Flask, request, jsonify, render_template
from utils.loader import cargar_faq
from utils.matcher import buscar_respuesta
import logging

app = Flask(__name__)

# --- CORRECCIÓN 1: Crear carpeta de logs si no existe ---
if not os.path.exists('logs'):
    os.makedirs('logs')

logging.basicConfig(filename="logs/chatbot.log", level=logging.INFO)

# Asegúrate de que este archivo exista en la carpeta 'data'
faq_data = cargar_faq("data/faq.json")

@app.route("/")
def home():
    return render_template("index.html")

# --- CORRECCIÓN 2: Cambiar la ruta para coincidir con el JavaScript ---
# Antes era "/api/chat", ahora es "/chatbot"
@app.route("/chatbot", methods=["POST"]) 
def chatbot():
    data = request.get_json() # Forma más segura de obtener el JSON
    
    if not data:
        return jsonify({"respuesta": "Error: No se recibieron datos JSON"}), 400

    # Esto busca "mensaje" (como lo envía tu JS) o "message" por si acaso
    mensaje = data.get("mensaje") or data.get("message") or ""

    logging.info(f"Pregunta recibida: {mensaje}")

    # Lógica de búsqueda
    respuesta = buscar_respuesta(mensaje, faq_data)

    # Esto coincide con lo que espera tu JS: data.respuesta
    return jsonify({"respuesta": respuesta})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)


