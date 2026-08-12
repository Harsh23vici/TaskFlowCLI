"""
TaskFlow CLI - A Simple Command-Line Task Manager
---------------------------------------------------
A menu-driven task manager application built for the
"Simple CLI-Based Application" internship task.

Features:
    - Add a task (title, description, due date, priority)
    - View all tasks (formatted table)
    - Mark a task as complete
    - Delete a task
    - Search/filter tasks by status or priority
    - Data is saved to a local JSON file so tasks persist
      between runs of the program.

Author: TaskFlow CLI
"""

import json
import os
from datetime import datetime

# ---------------------------------------------------------
# Constants
# ---------------------------------------------------------
DATA_FILE = "tasks.json"                 # file used to persist tasks
VALID_PRIORITIES = ["low", "medium", "high"]


# ---------------------------------------------------------
# Data persistence helpers
# ---------------------------------------------------------
def load_tasks():
    """Load tasks from the JSON data file.
    Returns an empty list if the file doesn't exist yet
    or if it's empty/corrupted (fails gracefully)."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, ValueError):
        # File exists but is empty/corrupted -> start fresh
        return []


def save_tasks(tasks):
    """Write the current list of tasks back to the JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


# ---------------------------------------------------------
# Input validation helpers
# ---------------------------------------------------------
def get_non_empty_input(prompt):
    """Keep asking until the user enters a non-empty string."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("  -> This field cannot be empty. Please try again.")


def get_valid_date(prompt):
    """Ask for a due date in YYYY-MM-DD format.
    Allows blank input (due date is optional)."""
    while True:
        value = input(prompt).strip()
        if value == "":
            return ""  # no due date set
        try:
            datetime.strptime(value, "%Y-%m-%d")
            return value
        except ValueError:
            print("  -> Invalid date format. Use YYYY-MM-DD (e.g. 2026-08-20).")


def get_valid_priority(prompt):
    """Ask for a priority and validate it against the allowed list."""
    while True:
        value = input(prompt).strip().lower()
        if value in VALID_PRIORITIES:
            return value
        print(f"  -> Priority must be one of: {', '.join(VALID_PRIORITIES)}")


def get_menu_choice(min_choice, max_choice):
    """Ask for a menu number and validate it's within range."""
    while True:
        raw = input("\nEnter your choice: ").strip()
        if raw.isdigit() and min_choice <= int(raw) <= max_choice:
            return int(raw)
        print(f"  -> Please enter a number between {min_choice} and {max_choice}.")


# ---------------------------------------------------------
# Core task operations
# ---------------------------------------------------------
def add_task(tasks):
    """Prompt the user for task details and append a new task."""
    print("\n--- Add New Task ---")
    title = get_non_empty_input("Task title: ")
    description = input("Description (optional): ").strip()
    due_date = get_valid_date("Due date (YYYY-MM-DD, optional): ")
    priority = get_valid_priority("Priority (low/medium/high): ")

    # New tasks get the next available numeric ID
    new_id = (max((t["id"] for t in tasks), default=0)) + 1

    task = {
        "id": new_id,
        "title": title,
        "description": description,
        "due_date": due_date,
        "priority": priority,
        "status": "pending",
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"\nTask #{new_id} added successfully.")


def view_tasks(tasks, filtered=None):
    """Display tasks in a simple formatted table.
    If 'filtered' is provided, display that subset instead of all tasks."""
    task_list = filtered if filtered is not None else tasks

    if not task_list:
        print("\nNo tasks to display.")
        return

    print("\n{:<4} {:<20} {:<10} {:<12} {:<10}".format(
        "ID", "Title", "Priority", "Due Date", "Status"))
    print("-" * 60)
    for t in task_list:
        print("{:<4} {:<20} {:<10} {:<12} {:<10}".format(
            t["id"],
            t["title"][:20],
            t["priority"],
            t["due_date"] if t["due_date"] else "-",
            t["status"],
        ))

    # Quick progress summary
    completed = sum(1 for t in task_list if t["status"] == "completed")
    print(f"\n{completed}/{len(task_list)} task(s) completed.")


def find_task_by_id(tasks, task_id):
    """Return the task dict matching task_id, or None if not found."""
    for t in tasks:
        if t["id"] == task_id:
            return t
    return None


def complete_task(tasks):
    """Mark a chosen task as completed."""
    view_tasks(tasks)
    if not tasks:
        return
    try:
        task_id = int(input("\nEnter the ID of the task to mark complete: "))
    except ValueError:
        print("  -> Please enter a valid numeric task ID.")
        return

    task = find_task_by_id(tasks, task_id)
    if task is None:
        print(f"  -> No task found with ID {task_id}.")
        return

    task["status"] = "completed"
    save_tasks(tasks)
    print(f"Task #{task_id} marked as completed.")


def delete_task(tasks):
    """Delete a chosen task after confirmation."""
    view_tasks(tasks)
    if not tasks:
        return
    try:
        task_id = int(input("\nEnter the ID of the task to delete: "))
    except ValueError:
        print("  -> Please enter a valid numeric task ID.")
        return

    task = find_task_by_id(tasks, task_id)
    if task is None:
        print(f"  -> No task found with ID {task_id}.")
        return

    confirm = input(f"Are you sure you want to delete '{task['title']}'? (y/n): ").strip().lower()
    if confirm == "y":
        tasks.remove(task)
        save_tasks(tasks)
        print(f"Task #{task_id} deleted.")
    else:
        print("Deletion cancelled.")


def search_tasks(tasks):
    """Search/filter tasks by status or priority."""
    print("\n--- Search / Filter Tasks ---")
    print("1. Filter by status (pending/completed)")
    print("2. Filter by priority (low/medium/high)")
    sub_choice = get_menu_choice(1, 2)

    if sub_choice == 1:
        status = input("Enter status (pending/completed): ").strip().lower()
        results = [t for t in tasks if t["status"] == status]
    else:
        priority = get_valid_priority("Enter priority (low/medium/high): ")
        results = [t for t in tasks if t["priority"] == priority]

    view_tasks(tasks, filtered=results)


# ---------------------------------------------------------
# Main program loop
# ---------------------------------------------------------
def print_menu():
    print("\n" + "=" * 40)
    print("       TaskFlow CLI - Task Manager")
    print("=" * 40)
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Mark Task as Complete")
    print("4. Delete Task")
    print("5. Search / Filter Tasks")
    print("6. Exit")


def main():
    """Main program flow:
    1. Load existing tasks from disk.
    2. Repeatedly show the menu and dispatch to the right function.
    3. Exit cleanly when the user chooses to quit."""
    tasks = load_tasks()
    print("Welcome to TaskFlow CLI!")

    while True:
        print_menu()
        choice = get_menu_choice(1, 6)

        if choice == 1:
            add_task(tasks)
        elif choice == 2:
            view_tasks(tasks)
        elif choice == 3:
            complete_task(tasks)
        elif choice == 4:
            delete_task(tasks)
        elif choice == 5:
            search_tasks(tasks)
        elif choice == 6:
            print("\nGoodbye! Your tasks have been saved.")
            break


if __name__ == "__main__":
    main()