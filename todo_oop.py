from task import Task

def add_task(tasks, title):
    tasks.append(Task(title))

def show_tasks(tasks):
    for number, task in enumerate(tasks, start=1):
        print(number, task)

def main():
    tasks = []
    add_task(tasks, "Купить хлеб")
    add_task(tasks, "Позвонить маме")
    add_task(tasks, "Понять классы")
    tasks[0].mark_done()
    show_tasks(tasks)



if __name__ == "__main__":
    main()
