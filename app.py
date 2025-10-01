from flask import Flask, jsonify, request
from tarea import Tarea

app = Flask(__name__)

tareas = [
    Tarea(1, "Aprender Flask", "Estudiar fundamentos en flask para parcial"),
    Tarea(2, "Estudiar para IA", "Repasar todo lo aprendido en clase para el parcial")
]

@app.route('/')
def inicio():
    return "Esta es otra prueba"

@app.route('/tareas', methods=['GET'])
def obtener_tareas():
    return jsonify([tarea.diccionario() for tarea in tareas])

@app.route('/tareas', methods=['POST'])
def crear_tarea():
    nueva_tarea = Tarea(id=request.json['id'],
                        titulo=request.json['titulo'],
                        descripcion=request.json['descripcion'])
    tareas.append(nueva_tarea)
    return jsonify(nueva_tarea.diccionario()), 201

@app.route('/<int:id>', methods=['PUT'])
def actualizar_tarea(id):
    tarea = next((t for t in tareas if t.id == id), None)
    if tarea is not None:
        tarea.titulo = request.json.get('titulo', tarea.titulo)
        tarea.descripcion = request.json.get('descripcion', tarea.descripcion)
        return jsonify(tarea.diccionario())
    return jsonify({"error": "Tarea no encontrada"}), 404

@app.route('/tareas/<int:id>', methods=['DELETE'])
def eliminar_tarea(id):
    global tareas
    tareas = [t for t in tareas if t.id != id]
    return jsonify({'resultado': True})

@app.errorhandler(404)
def not_found(error):
    return {"error":"Recurso no encontrado"}, 404

if __name__ == '__main__':
    app.run(debug=True)