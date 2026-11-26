
import json
import os
from datetime import datetime

TASKS_FILE = "tasks.json"

PRIORITIES = {
    "1": "High",
    "2": "Medium",
    "3": "Low"
}


def load_tasks():
    """Load tasks and support older task formats."""
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r", encoding="utf-8") as file:
            tasks = json.load(file)

        # Keep compatibility with tasks created by the original version.
        for task in tasks:
            task.setdefault("done", False)
            task.setdefault("priority", "Medium")
            task.setdefault("due_date", "")

        return tasks

    return []


def save_tasks(tasks):
    """Save tasks to the JSON file."""
    with open(TASKS_FILE, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2, ensure_ascii=False)


def choose_priority(current=None):
    """Get a valid task priority."""
    while True:
        print("\nSelect priority:")
        print("1. High")
        print("2. Medium")
        print("3. Low")

        prompt = "Choose priority (1-3)"
        if current:
            prompt += f" [Enter to keep {current}]"

        choice = input(prompt + ": ").strip()

        if not choice and current:
            return current

        if choice in PRIORITIES:
            return PRIORITIES[choice]

        print("Invalid priority. Please choose 1, 2, or 3.")


def get_due_date(current=None):
    """Get and validate an optional due date."""
    while True:
        if current:
            prompt = f"Enter due date (YYYY-MM-DD) [Enter to keep {current}, 'none' to clear]: "
        else:
            prompt = "Enter due date (YYYY-MM-DD) or press Enter to skip: "

        value = input(prompt).strip()

        if not value:
            return current or ""

        if value.lower() == "none":
            return ""

        try:
            datetime.strptime(value, "%Y-%m-%d")
            return value
        except ValueError:
            print("Invalid date. Use YYYY-MM-DD format.")


def show_tasks(tasks):
    """Display all tasks with their details."""
    if not tasks:
        print("\nYour to-do list is empty.\n")
        return

    print("\n========== YOUR TASKS ==========")

    for index, task in enumerate(tasks, start=1):
        status = "✓ Completed" if task["done"] else "Pending"

        print(f"\n{index}. {task['title']}")
        print(f"   Status: {status}")
        print(f"   Priority: {task['priority']}")
        print(f"   Due date: {task['due_date'] or 'Not set'}")

    print("\n================================\n")


def add_task(tasks):
    """Add a new task with priority and due date."""
    title = input("Enter task title: ").strip()

    if not title:
        print("Task title cannot be empty.")
        return

    priority = choose_priority()
    due_date = get_due_date()

    task = {
        "title": title,
        "done": False,
        "priority": priority,
        "due_date": due_date
    }

    tasks.append(task)
    save_tasks(tasks)

    print(f'\nTask "{title}" added successfully!')


def select_task(tasks, message):
    """Select a task using its displayed number."""
    if not tasks:
        print("\nNo tasks available.")
        return None

    show_tasks(tasks)

    try:
        number = int(input(message))

        if 1 <= number <= len(tasks):
            return tasks[number - 1]

        print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")

    return None


def complete_task(tasks):
    """Mark a task as completed."""
    task = select_task(tasks, "Enter task number to complete: ")

    if task is None:
        return

    if task["done"]:
        print("This task is already completed.")
        return

    task["done"] = True
    save_tasks(tasks)

    print("Task marked as completed!")


def delete_task(tasks):
    """Delete a selected task."""
    task = select_task(tasks, "Enter task number to delete: ")

    if task is None:
        return

    tasks.remove(task)
    save_tasks(tasks)

    print(f'Task "{task["title"]}" deleted successfully!')


def edit_task(tasks):
    """Edit an existing task."""
    task = select_task(tasks, "Enter task number to edit: ")

    if task is None:
        return

    print("\nPress Enter to keep the current value.")

    new_title = input(f"New title [{task['title']}]: ").strip()

    if new_title:
        task["title"] = new_title

    task["priority"] = choose_priority(task["priority"])
    task["due_date"] = get_due_date(task["due_date"])

    save_tasks(tasks)

    print("Task updated successfully!")


def search_tasks(tasks):
    """Search tasks by title."""
    keyword = input("Enter a keyword to search: ").strip().lower()

    if not keyword:
        print("Search keyword cannot be empty.")
        return

    results = [
        task for task in tasks
        if keyword in task["title"].lower()
    ]

    if not results:
        print("\nNo matching tasks found.")
        return

    print(f"\nFound {len(results)} matching task(s):")

    for task in results:
        status = "Completed" if task["done"] else "Pending"
        print(f"- {task['title']} | {status} | {task['priority']}")


def show_statistics(tasks):
    """Display task statistics."""
    total = len(tasks)
    completed = sum(1 for task in tasks if task["done"])
    pending = total - completed

    high = sum(1 for task in tasks if task["priority"] == "High")
    medium = sum(1 for task in tasks if task["priority"] == "Medium")
    low = sum(1 for task in tasks if task["priority"] == "Low")

    print("\n========== TASK STATISTICS ==========")
    print(f"Total tasks: {total}")
    print(f"Completed tasks: {completed}")
    print(f"Pending tasks: {pending}")
    print("-------------------------------------")
    print(f"High priority: {high}")
    print(f"Medium priority: {medium}")
    print(f"Low priority: {low}")

    if total > 0:
        percentage = (completed / total) * 100
        print(f"Completion rate: {percentage:.1f}%")

    print("=====================================\n")


def main():
    tasks = load_tasks()

    print("\n================================")
    print("       PYTHON TASK MANAGER")
    print("================================")

    while True:
        print("\n1. View all tasks")
        print("2. Add new task")
        print("3. Mark task as completed")
        print("4. Delete task")
        print("5. Edit task")
        print("6. Search tasks")
        print("7. View statistics")
        print("8. Quit")

        choice = input("\nChoose an option (1-8): ").strip()

        if choice == "1":
            show_tasks(tasks)

        elif choice == "2":
            add_task(tasks)

        elif choice == "3":
            complete_task(tasks)

        elif choice == "4":
            delete_task(tasks)

        elif choice == "5":
            edit_task(tasks)

        elif choice == "6":
            search_tasks(tasks)

        elif choice == "7":
            show_statistics(tasks)

        elif choice == "8":
            print("\nGoodbye!")
            break

        else:
            print("Invalid choice. Please select 1-8.")


if __name__ == "__main__":
    main()
