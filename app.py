from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import os
from datetime import datetime

app = Flask(__name__)
CORS(app)

DB_FILE = 'db.json'

def read_db():
    if not os.path.exists(DB_FILE):
        with open(DB_FILE, 'w') as f:
            json.dump([], f)
    with open(DB_FILE, 'r') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def write_db(data):
    with open(DB_FILE, 'w') as f:
        json.dump(data, f, indent=4)

@app.route('/investments', methods=['GET'])
def get_investments():
    return jsonify(read_db())

@app.route('/investments', methods=['POST'])
def add_investment():
    db = read_db()
    new_investment = request.get_json()

    # Validação do valor
    try:
        valor = float(new_investment.get('valor', 0))
        if valor < 1:
            return jsonify({'error': 'O valor investido deve ser maior ou igual a 1'}), 400
    except:
        return jsonify({'error': 'Valor inválido'}), 400

    # Validação da data
    try:
        data_str = new_investment.get('data', '')
        data_invest = datetime.strptime(data_str, '%Y-%m-%d').date()
        if data_invest > datetime.now().date():
            return jsonify({'error': 'A data não pode ser futura'}), 400
    except:
        return jsonify({'error': 'Data inválida'}), 400

    db.append(new_investment)
    write_db(db)
    return jsonify({'message': 'Investimento adicionado com sucesso'}), 201

@app.route('/investments/<int:index>', methods=['PUT'])
def update_investment(index):
    db = read_db()
    if index < 0 or index >= len(db):
        return jsonify({'error': 'Investimento não encontrado'}), 404

    updated = request.get_json()

    try:
        valor = float(updated.get('valor', 0))
        if valor < 1:
            return jsonify({'error': 'O valor investido deve ser maior ou igual a 1'}), 400
    except:
        return jsonify({'error': 'Valor inválido'}), 400

    try:
        data_str = updated.get('data', '')
        data_invest = datetime.strptime(data_str, '%Y-%m-%d').date()
        if data_invest > datetime.now().date():
            return jsonify({'error': 'A data não pode ser futura'}), 400
    except:
        return jsonify({'error': 'Data inválida'}), 400

    db[index] = updated
    write_db(db)
    return jsonify({'message': 'Investimento atualizado com sucesso'}), 200

@app.route('/investments/<int:index>', methods=['DELETE'])
def delete_investment(index):
    db = read_db()
    if index < 0 or index >= len(db):
        return jsonify({'error': 'Investimento não encontrado'}), 404

    db.pop(index)
    write_db(db)
    return jsonify({'message': 'Investimento excluído com sucesso'})

if __name__ == '__main__':
    app.run(debug=True)
