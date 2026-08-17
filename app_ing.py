import json
import os
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

# Nombre del archivo donde se guardará tu progreso de ingeniería
ARCHIVO_JSON = "progreso_ingenieria.json"


# Función interna para leer el JSON de forma segura
def cargar_progreso():
    # Si el archivo no existe, lo creamos vacío al principio
    if not os.path.exists(ARCHIVO_JSON):
        return {}
    with open(ARCHIVO_JSON, "r", encoding="utf-8") as f:
        return json.load(f)


# Función interna para guardar el JSON en el disco duro
def guardar_progreso(datos):
    with open(ARCHIVO_JSON, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4)


@app.route("/")
def inicio():
    # Buscamos tu diseño web (recuerda meter el HTML adentro de la carpeta 'templates')
    return render_template("index.html")


# RUTA 1: Envía las materias guardadas en el JSON hacia tu HTML
@app.route("/obtener-progreso", methods=["GET"])
def obtener_progreso():
    progreso = cargar_progreso()
    return jsonify(progreso)


# RUTA 2: Recibe los clics de la pantalla y actualiza el archivo JSON
@app.route("/actualizar-materia", methods=["POST"])
def actualizar_materia():
    datos_recibidos = request.get_json()
    materia_id = datos_recibidos.get("id")
    estado_aprobado = datos_recibidos.get("aprobado")  # True o False

    # Leemos lo que había antes, modificamos el estado de esta materia y guardamos
    progreso = cargar_progreso()
    progreso[materia_id] = estado_aprobado
    guardar_progreso(progreso)

    return jsonify({"status": "success", "mensaje": "Progreso guardado"})


if __name__ == "__main__":
    app.run(debug=True, port=8000)
