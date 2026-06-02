import json
import os

TASKS_FILE = "tasks.json"


def load_tasks():
    """Load tasks from the file, or return an empty list if none exist."""
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r") as f:
            return json.load(f)
    return []


def save_tasks(tasks):
    """Save the current list of tasks to the file."""
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def show_tasks(tasks):
    """Display all tasks with their status."""
    if not tasks:
        print("\nYour to-do list is empty.\n")
        return
    print("\nYour Tasks:")
    for index, task in enumerate(tasks, start=1):
        status = "✓" if task["done"] else " "
        print(f"  {index}. [{status}] {task['title']}")
    print()


def add_task(tasks):
    """Add a new task."""
    title = input("Enter the task: ").strip()
    if title:
        tasks.append({"title": title, "done": False})
        save_tasks(tasks)
        print(f'Added: "{title}"')
    else:
        print("Task cannot be empty.")


def complete_task(tasks):
    """Mark a task as done."""
    show_tasks(tasks)
    if not tasks:
        return
    try:
        num = int(input("Enter the task number to mark done: "))
        if 1 <= num <= len(tasks):
            tasks[num - 1]["done"] = True
            save_tasks(tasks)
            print("Task marked as done.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")


def delete_task(tasks):
    """Delete a task."""
    show_tasks(tasks)
    if not tasks:
        return
    try:
        num = int(input("Enter the task number to delete: "))
        if 1 <= num <= len(tasks):
            removed = tasks.pop(num - 1)
            save_tasks(tasks)
            print(f'Deleted: "{removed["title"]}"')
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")


def main():
    tasks = load_tasks()
    print("=== My To-Do List ===")

    while True:
        print("1. View tasks")
        print("2. Add task")
        print("3. Mark task as done")
        print("4. Delete task")
        print("5. Quit")
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please pick 1-5.")


if __name__ == "__main__":
    main()