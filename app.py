from flask import Flask, jsonify, request
from todo_oop import load_tasks, save_tasks, add_task

app = Flask(__name__)
app.json.ensure_ascii = False


@app.route("/")
def home():
    return "Привет из Flask!"

@app.route("/about")
def home_about():
    return "Привет мир!"

@app.route("/tasks")
def get_tasks():
    tasks = load_tasks("tasks.json")
    data = []
    for task in  tasks:
        data.append({"title": task.title, "done": task.done})
    return jsonify(data)

@app.route("/tasks", methods=["POST"])
def add_task_route():
    data = request.get_json(silent=True)
    if not data or "title" not in data:
        return jsonify({"error": "name is required"}), 400
    tasks = load_tasks("tasks.json")
    add_task(tasks, data["title"])
    task = tasks[-1]
    save_tasks(tasks, "tasks.json")
    return jsonify({"title": task.title, "done": task.done}), 201

if __name__ == "__main__":
    app.run(debug=True)
