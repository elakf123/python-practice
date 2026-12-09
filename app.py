from flask import Flask, jsonify
from todo_oop import load_tasks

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

if __name__ == "__main__":
    app.run(debug=True)
