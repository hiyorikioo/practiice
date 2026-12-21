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