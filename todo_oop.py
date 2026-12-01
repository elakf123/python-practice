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

def mark_task_done(tasks, number):
    if number < 1 or number > len(tasks):
        return False
    tasks[number - 1].mark_done()
    return True

def remove_task(tasks, number):
    if number < 1 or number > len(tasks):
        return False
    tasks.pop(number - 1)
    return True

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
    while True:
        print("\n1. Показать задачи")
        print("2. Добавить задачу")
        print("3. Отметить выполненной")
        print("4. Удалить задачу")
        print("0. Выход")
        choice = input("Выберите действие: ")
        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            title = input("Название задачи: ")
            add_task(tasks, title)
            save_tasks(tasks, "tasks.json")
        elif choice == "3":
            try:
                number = int(input("Номер задачи: "))
            except ValueError:
                print("Нужно ввести число")
                continue
            if mark_task_done(tasks, number):
                save_tasks(tasks, "tasks.json")
            else: print("Нет задачи с таким номером")
        elif choice == "4":
            try:
                number = int(input("Номер задачи: "))
            except ValueError:
                print("Нужно ввести число")
                continue
            if remove_task(tasks, number):
                save_tasks(tasks, "tasks.json")
            else: print("Нет задачи с таким номером")
        elif choice == "0":
            break   
        else: print("Неизвестная команда")


if __name__ == "__main__":
    main()
