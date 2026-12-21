from logger import log_action
tasks = []

def add_task(title):
    tasks.append({"id": len(tasks) + 1, "title": title, "done": False})
    print(f"Задача добавлена: {title}")

def list_tasks():
    for t in tasks:
        status = "✓" if t["done"] else " "
        print(f"[{status}] {t['id']}. {t['title']}")

if __name__ == "__main__":
    add_task("Проверить почту")
    add_task("Подготовить отчёт")
    list_tasks()

def add_task(title):
    tasks.append({"id": len(tasks) + 1, "title": title, "done": False})
    log_action(f"Добавлена задача: {title}")
    print(f"Задача добавлена: {title}")

def delete_task(task_id):
    global tasks
    tasks = [t for t in tasks if t["id"] != task_id]
    log_action(f"Удалена задача: {task_id}")
    print(f"Задача {task_id} удалена")