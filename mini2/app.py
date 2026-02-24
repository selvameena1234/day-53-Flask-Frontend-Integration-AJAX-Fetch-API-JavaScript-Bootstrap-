from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# In-memory task list
tasks = []

@app.route('/')
def index():
    return render_template('index.html', tasks=tasks)

@app.route('/add_task', methods=['POST'])
def add_task():
    data = request.get_json()
    task = data.get("task")
    if not task:
        return jsonify({"error": "Task cannot be empty"}), 400
    tasks.append(task)
    return jsonify({"message": "Task added successfully", "tasks": tasks})

@app.route('/delete_task', methods=['POST'])
def delete_task():
    data = request.get_json()
    task = data.get("task")
    if task in tasks:
        tasks.remove(task)
        return jsonify({"message": "Task removed", "tasks": tasks})
    return jsonify({"error": "Task not found"}), 404

if __name__ == '__main__':
    app.run(debug=True)