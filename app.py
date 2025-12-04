from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)
TODO_FILE = '/data/todos.json'

def load_todos():
    if os.path.exists(TODO_FILE):
        with open(TODO_FILE, 'r') as f:
            return json.load(f)
    return []

def save_todos(todos):
    os.makedirs('/data', exist_ok=True)
    with open(TODO_FILE, 'w') as f:
        json.dump(todos, f)

@app.route('/todos', methods=['GET'])
def get_todos():
    return jsonify(load_todos())

@app.route('/todos', methods=['POST'])
def add_todo():
    todos = load_todos()
    todos.append(request.json['task'])
    save_todos(todos)
    return jsonify({"message": "Added!"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
