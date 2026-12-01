import json
from task import Task

def add_task(tasks, title):
    tasks.append(Task(title))

def show_tasks(tasks):
    for number, task in enumerate(tasks, start=1):
        print(number, task)

def save_tasks(tasks, filename):
    data = []
    for task in tasks:
        data.append({"title": task.title, "done": task.done})
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)

def load_tasks(filename):
    tasks = []
    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return tasks
    for item in data:
        task = Task(item["title"])
        task.done = item["done"]
        tasks.append(task)
    return tasks


def main():
    tasks = load_tasks("tasks.json")
    add_task(tasks, "Новая задача")
    show_tasks(tasks)
    save_tasks(tasks, "tasks.json")


if __name__ == "__main__":
    main()
