"""
API REST CRUD para gestión de Tareas (ToDo)
Este archivo será desarrollado siguiendo TDD (Test-Driven Development)
"""

from flask import Flask, jsonify, request

app = Flask(__name__)

# Base de datos en memoria (simulación simple)
tareas = []
siguiente_id = 1


@app.route('/')
def home():
    """Endpoint de bienvenida"""
    return jsonify({"mensaje": "API de Tareas - TDD/DevOps"})


@app.route('/tareas', methods=['POST'])
def crear_tarea():
    """Crear una nueva tarea"""
    global siguiente_id
    data = request.get_json()
    
    nueva_tarea = {
        'id': siguiente_id,
        'titulo': data.get('titulo'),
        'descripcion': data.get('descripcion', '')
    }
    
    tareas.append(nueva_tarea)
    siguiente_id += 1
    
    return jsonify(nueva_tarea), 201

#colocamos otras tareas
@app.route('/tareas', methods=['GET'])
def obtener_tareas():
    """Obtener todas las tareas"""
    return jsonify(tareas), 200


def buscar_tarea_por_id(id):
    """Función helper para buscar tarea por ID"""
    for tarea in tareas:
        if tarea['id'] == id:
            return tarea
    return None


@app.route('/tareas/<int:id>', methods=['GET'])
def obtener_tarea(id):
    """Obtener una tarea por ID"""
    tarea = buscar_tarea_por_id(id)
    if tarea:
        return jsonify(tarea), 200
    return jsonify({"error": "Tarea no encontrada"}), 404


# Las siguientes funciones se implementarán siguiendo TDD
# Paso 1: RED - Escribimos tests que fallan
# Paso 2: GREEN - Implementamos código mínimo
# Paso 3: REFACTOR - Mejoramos el código


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
