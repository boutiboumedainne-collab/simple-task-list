import json
import os
import sys

TASKS_FILE = "tasks.json"

def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    try:
        with open(TASKS_FILE, 'r') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []

def save_tasks(tasks):
    try:
        with open(TASKS_FILE, 'w') as f:
            json.dump(tasks, f, indent=4)
        print("Tasks saved successfully.")
    except IOError as e:
        print(f"Error saving tasks: {e}")

def add_task(tasks):
    title = input("Enter task title: ").strip()
    if not title:
        print("Task title cannot be empty.")
        return
    
    new_id = 1
    if tasks:
        new_id = max(t["id"] for t in tasks) + 1
    
    task = {
        "id": new_id,
        "title": title,
        "done": False
    }
    tasks.append(task)
    print(f"Task '{title}' added with ID {new_id}.")

def list_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return
    
    print("\n--- Task List ---")
    for task in tasks:
        status = "[x]" if task["done"] else "[ ]"
        print(f"{task['id']}. {status} {task['title']}")
    print("-----------------\n")

def mark_done(tasks):
    list_tasks(tasks)
    try:
        task_id = int(input("Enter task ID to mark as done: "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        return

    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            print(f"Task '{task['title']}' marked as done.")
            return
    
    print(f"Task with ID {task_id} not found.")

def main():
    tasks = load_tasks()

    while True:
        print("\n=== Task Manager ===")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Done")
        print("4. Save and Exit")
        
        choice = input("Enter your choice (1-4): ").strip()

        if choice == '1':
            add_task(tasks)
        elif choice == '2':
            list_tasks(tasks)
        elif choice == '3':
            mark_done(tasks)
        elif choice == '4':
            save_tasks(tasks)
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
