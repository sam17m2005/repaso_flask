from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/')
def root():
    return 'Hola mundo'

@app.route('/usuarios/<user_id>')
def get_user(user_id):
    user = {'id':user_id, 'nombre': 'test', 'telefono':'999-444-333'}
    query = request.args.get('query')
    if query:
        user['query'] = query
    return jsonify(user), 200

@app.route('/usuarios', methods=['POST'])
def create_user():
    data = request.get_json()
    data['status']='user created'
    return jsonify(data), 201

'''
GET -> Obtener info de una BD
POST -> Guardar info
PUT -> Actualiza
DELETE -> Borra
'''

if __name__ == '__main__':
    app.run(debug=True)