# todoApp.py
import json
import os

FILE_NAME = "tasks.json"


def load_tasks():
    """Load tasks from file; create file if not present."""
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []


def save_tasks(tasks):
    """Save tasks to JSON file."""
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


def add_task(tasks):
    """Add a new task."""
    title = input("Enter task title: ")
    tag = input("Enter tag (optional): ")
    due = input("Enter due date (optional, e.g. 20/12/2025): ")

    task = {
        "title": title,
        "done": False,
        "tag": tag,
        "due": due
    }

    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully!")


def view_tasks(tasks):
    """View all tasks."""
    if not tasks:
        print("No tasks found.")
        return

    print("\n===== TASK LIST =====")
    for index, task in enumerate(tasks):
        status = "✔ Done" if task["done"] else "❌ Not Done"
        print(f"{index + 1}. {task['title']} [{status}]  Tag: {task['tag']}  Due: {task['due']}")
    print("=====================\n")


def mark_task_done(tasks):
    """Mark a task as done."""
    view_tasks(tasks)
    if not tasks:
        return

    try:
        choice = int(input("Enter task number to mark done: "))
        tasks[choice - 1]["done"] = True
        save_tasks(tasks)
        print("Task marked as done!")
    except (ValueError, IndexError):
        print("Invalid choice!")


def delete_task(tasks):
    """Delete a task."""
    view_tasks(tasks)
    if not tasks:
        return

    try:
        choice = int(input("Enter task number to delete: "))
        tasks.pop(choice - 1)
        save_tasks(tasks)
        print("Task deleted successfully!")
    except (ValueError, IndexError):
        print("Invalid selection!")


def menu():
    """Main menu with loop."""
    tasks = load_tasks()

    while True:
        print("===== TO-DO LIST MENU =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task Done")
        print("4. Delete Task")
        print("5. Exit")
        print("===========================")

        choice = input("Choose an option: ")

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            mark_task_done(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Try again.\n")


if __name__ == "__main__":
    menu()
