import json
import os

FILE_NAME = "tasks.json"
VALID_PRIORITIES = {"high", "medium", "low"}


def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        # Load saved list of task dictionaries from JSON file
        return json.load(file)


def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        # Write updated tasks back to disk in readable JSON format
        json.dump(tasks, file, indent=2)


def add_task(tasks):
    title = input("Enter task: ").strip()
    if not title:
        print("Task cannot be empty.\n")
        return

    priority = input("Priority (high/medium/low) [default: medium]: ").strip().lower()
    # Default to medium if the user leaves it blank or types an invalid value
    if priority not in VALID_PRIORITIES:
        priority = "medium"

    tasks.append({"title": title, "priority": priority, "done": False})
    save_tasks(tasks)
    print(f"Task added with {priority.upper()} priority!\n")


def view_tasks(tasks):
    if not tasks:
        print("\nNo tasks yet.\n")
        return
    print("\n--- Your To-Do List ---")
    for index, task in enumerate(tasks, start=1):
        status = "Done" if task["done"] else "Pending"
        # Use .get() so older tasks saved without a priority still display cleanly
        priority = task.get("priority", "medium").upper()
        print(f"{index}. [{status}] ({priority}) {task['title']}")
    print()


def mark_done(tasks):
    view_tasks(tasks)
    if not tasks:
        return
    try:
        num = int(input("Enter task number to mark as done: "))
        if 1 <= num <= len(tasks):
            # Flip the selected task's status flag using 0-based indexing
            tasks[num - 1]["done"] = True
            save_tasks(tasks)
            print("Marked as done!\n")
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("Please enter a valid number.\n")


def delete_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return
    try:
        num = int(input("Enter task number to delete: "))
        if 1 <= num <= len(tasks):
            # Remove the chosen task from the list by index
            removed = tasks.pop(num - 1)
            save_tasks(tasks)
            print(f"Deleted: {removed['title']}\n")
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("Please enter a valid number.\n")


def main():
    tasks = load_tasks()
    while True:
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Done")
        print("4. Delete Task")
        print("5. Exit")
        choice = input("Choose (1-5): ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            mark_done(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            break
        else:
            print("Invalid choice.\n")


if __name__ == "__main__":
    main()
