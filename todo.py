#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
In-Memory Python Todo App (Phase III)
Extreme simplicity, zero crashes, and professional English UX.
"""

import calendar
from datetime import datetime, timedelta

# Global simple state
tasks = []
id_counter = 1

def display_tasks(task_list=None):
    """Display provided tasks (or all tasks) with emojis and formatting."""
    print("\n" + "=" * 50)
    print("      📋 YOUR TODO LIST")
    print("=" * 50)

    target_list = task_list if task_list is not None else tasks

    if not target_list:
        print("No tasks to show! ✨")
    else:
        for idx, task in enumerate(target_list, 1):
            status = "✅" if task["completed"] else "❌"
            priority = task.get("priority", "Medium")
            tags = ", ".join(task.get("tags", [])) or "No tags"

            due_date = task.get("due_date")
            recurring = task.get("recurring")

            prefix, suffix = get_time_markers(due_date)
            due_str = f" | Due: {due_date.strftime('%Y-%m-%d %H:%M')}" if due_date else " | No due date"
            rec_str = f" | 🔄 {recurring}" if recurring else ""

            print(f"{idx}. {status} {prefix}{task['title']}{suffix}")
            print(f"   [{priority}] | Tags: {tags}{due_str}{rec_str}")
    print("=" * 50)

def add_task():
    """Add a new task to the list."""
    global id_counter
    title = input("Enter task title: ").strip()

    if not title:
        print("Error: Title cannot be empty. Please try again. ⚠️")
        return

    print("\nSelect Priority:")
    print("1. High")
    print("2. Medium")
    print("3. Low")
    p_choice = input("Choice (default 2): ").strip()

    priority = "Medium"
    if p_choice == "1": priority = "High"
    elif p_choice == "3": priority = "Low"

    tags_input = input("Enter tags (comma separated, optional): ").strip()
    tags = [t.strip().lower() for t in tags_input.split(",") if t.strip()] if tags_input else []

    new_task = {
        "id": id_counter,
        "title": title,
        "completed": False,
        "priority": priority,
        "tags": tags,
        "due_date": None,
        "recurring": None,
        "last_completed": None
    }
    tasks.append(new_task)
    print(f"Success! Task added with ID: {id_counter} ✅")
    id_counter += 1

def set_priority():
    """Update priority for an existing task."""
    display_tasks()
    if not tasks: return

    try:
        idx_input = input("\nEnter task number to set priority: ").strip()
        idx = int(idx_input) - 1

        if 0 <= idx < len(tasks):
            print("\nSelect New Priority:")
            print("1. High")
            print("2. Medium")
            print("3. Low")
            p_choice = input("Choice: ").strip()

            if p_choice == "1": tasks[idx]["priority"] = "High"
            elif p_choice == "2": tasks[idx]["priority"] = "Medium"
            elif p_choice == "3": tasks[idx]["priority"] = "Low"
            else:
                print("Invalid choice! No changes made. ⚠️")
                return

            print("Priority updated successfully! ✨")
        else:
            print("Error: That number is not in the list. ⚠️")
    except ValueError:
        print("Invalid input: Please enter a numeric value. ⚠️")

def manage_tags():
    """Update tags for an existing task."""
    display_tasks()
    if not tasks: return

    try:
        idx_input = input("\nEnter task number to manage tags: ").strip()
        idx = int(idx_input) - 1

        if 0 <= idx < len(tasks):
            tags_input = input("Enter new tags (comma separated): ").strip()
            tags = [t.strip().lower() for t in tags_input.split(",") if t.strip()] if tags_input else []
            tasks[idx]["tags"] = tags
            print("Tags updated successfully! ✨")
        else:
            print("Error: That number is not in the list. ⚠️")
    except ValueError:
        print("Invalid input: Please enter a numeric value. ⚠️")

def toggle_task():
    """Toggle the completion status of a task."""
    display_tasks()
    if not tasks:
        return

    try:
        idx_input = input("\nEnter task number to mark/unmark: ").strip()
        idx = int(idx_input) - 1

        if 0 <= idx < len(tasks):
            task = tasks[idx]
            task["completed"] = not task["completed"]

            # Recurrence logic
            if task["completed"] and task.get("recurring"):
                task["last_completed"] = datetime.now()
                next_due = calculate_next_due(task["due_date"], task["recurring"])
                task["due_date"] = next_due
                task["completed"] = False
                print(f"Recurring task completed! Next due date: {next_due.strftime('%Y-%m-%d %H:%M')} 🔄")
            else:
                status_text = "Completed" if task["completed"] else "Pending"
                print(f"Status updated! The task is now '{status_text}'. ✨")
        else:
            print("Error: That number is not in the list. ⚠️")
    except ValueError:
        print("Invalid input: Please enter a numeric value. ⚠️")

def update_task():
    """Update task title."""
    display_tasks()
    if not tasks:
        return

    try:
        idx_input = input("\nEnter task number to update: ").strip()
        idx = int(idx_input) - 1

        if 0 <= idx < len(tasks):
            new_title = input("Enter new title: ").strip()
            if not new_title:
                print("Error: New title cannot be empty. ⚠️")
                return
            tasks[idx]["title"] = new_title
            print("Task updated successfully! ✨")
        else:
            print("Error: That number is not in the list. ⚠️")
    except ValueError:
        print("Invalid input: Please enter a numeric value. ⚠️")

def delete_task():
    """Delete task from the list."""
    display_tasks()
    if not tasks:
        return

    try:
        idx_input = input("\nEnter task number to delete: ").strip()
        idx = int(idx_input) - 1

        if 0 <= idx < len(tasks):
            removed_task = tasks.pop(idx)
            print(f"Task '{removed_task['title']}' has been deleted! 🗑️")
        else:
            print("Error: That number is not in the list. ⚠️")
    except ValueError:
        print("Invalid input: Please enter a numeric value. ⚠️")

def search_tasks():
    """Search for tasks by keyword in title."""
    keyword = input("Enter search keyword: ").strip().lower()
    if not keyword:
        print("Error: Search keyword cannot be empty. ⚠️")
        return

    matches = [t for t in tasks if keyword in t["title"].lower()]
    print(f"\nSearch Results for '{keyword}':")
    display_tasks(matches)

def filter_tasks():
    """Filter tasks by status, priority, or tag."""
    print("\n--- FILTER OPTIONS ---")
    print("1. By Completion Status")
    print("2. By Priority")
    print("3. By Tag")
    f_choice = input("Choice: ").strip()

    filtered = []
    if f_choice == "1":
        print("a. Completed Only")
        print("b. Pending Only")
        s_choice = input("Sub-choice: ").strip().lower()
        if s_choice == "a": filtered = [t for t in tasks if t["completed"]]
        elif s_choice == "b": filtered = [t for t in tasks if not t["completed"]]
    elif f_choice == "2":
        p_val = input("Enter priority (High/Medium/Low): ").strip().capitalize()
        filtered = [t for t in tasks if t.get("priority", "Medium") == p_val]
    elif f_choice == "3":
        t_val = input("Enter single tag: ").strip().lower()
        filtered = [t for t in tasks if t_val in t.get("tags", [])]
    else:
        print("Invalid filter pick! ⚠️")
        return

    display_tasks(filtered)

def sort_tasks():
    """Sort and display tasks temporarily."""
    print("\n--- SORT OPTIONS ---")
    print("1. By Priority (High -> Medium -> Low)")
    print("2. Alphabetically by Title (A-Z)")
    print("3. By Completion (Pending first)")
    s_choice = input("Choice: ").strip()

    p_map = {"High": 0, "Medium": 1, "Low": 2}
    sorted_tasks = []

    if s_choice == "1":
        sorted_tasks = sorted(tasks, key=lambda x: p_map.get(x.get("priority", "Medium"), 1))
    elif s_choice == "2":
        sorted_tasks = sorted(tasks, key=lambda x: x["title"].lower())
    elif s_choice == "3":
        sorted_tasks = sorted(tasks, key=lambda x: x["completed"])
    else:
        print("Invalid sort pick! ⚠️")
        return

    display_tasks(sorted_tasks)

def calculate_next_due(current_due, interval):
    """Calculate the next due date based on the interval."""
    if not current_due:
        return None

    if interval == "Daily":
        return current_due + timedelta(days=1)
    elif interval == "Weekly":
        return current_due + timedelta(weeks=1)
    elif interval == "Monthly":
        # Handle month end logic: move to same day next month, or last day if shorter
        month = current_due.month
        year = current_due.year

        next_month = month + 1
        next_year = year
        if next_month > 12:
            next_month = 1
            next_year += 1

        _, last_day_next = calendar.monthrange(next_year, next_month)
        day = min(current_due.day, last_day_next)

        return current_due.replace(year=next_year, month=next_month, day=day)
    return None

def get_time_markers(due_date):
    """Return visual markers for overdue or upcoming tasks."""
    if not due_date:
        return "", ""

    now = datetime.now()
    prefix = ""
    suffix = ""

    if due_date < now:
        prefix = "⚠️ OVERDUE "
    elif now <= due_date <= now + timedelta(hours=1):
        suffix = " 🔔 Reminder"

    return prefix, suffix

def set_due_date():
    """Set a due date for an existing task."""
    display_tasks()
    if not tasks: return

    try:
        idx_input = input("\nEnter task number to set due date: ").strip()
        idx = int(idx_input) - 1

        if 0 <= idx < len(tasks):
            print("\nEnter due date (YYYY-MM-DD) or (YYYY-MM-DD HH:MM):")
            date_str = input("Date: ").strip()

            formats = ["%Y-%m-%d", "%Y-%m-%d %H:%M"]
            due_date = None
            for fmt in formats:
                try:
                    due_date = datetime.strptime(date_str, fmt)
                    break
                except ValueError:
                    continue

            if due_date:
                tasks[idx]["due_date"] = due_date
                print(f"Success! Due date set to {due_date.strftime('%Y-%m-%d %H:%M')} ✅")
            else:
                print("Error: Invalid date format. Please use YYYY-MM-DD or YYYY-MM-DD HH:MM. ⚠️")
        else:
            print("Error: That number is not in the list. ⚠️")
    except ValueError:
        print("Invalid input: Please enter a numeric value. ⚠️")

def set_recurrence():
    """Set a recurrence interval for an existing task."""
    display_tasks()
    if not tasks: return

    try:
        idx_input = input("\nEnter task number to set recurrence: ").strip()
        idx = int(idx_input) - 1

        if 0 <= idx < len(tasks):
            if not tasks[idx].get("due_date"):
                print("Error: Please set an initial due date first. ⚠️")
                return

            print("\nSelect Recurrence Interval:")
            print("1. Daily")
            print("2. Weekly")
            print("3. Monthly")
            print("4. Clear Recurrence")
            r_choice = input("Choice: ").strip()

            if r_choice == "1": tasks[idx]["recurring"] = "Daily"
            elif r_choice == "2": tasks[idx]["recurring"] = "Weekly"
            elif r_choice == "3": tasks[idx]["recurring"] = "Monthly"
            elif r_choice == "4": tasks[idx]["recurring"] = None
            else:
                print("Invalid choice! No changes made. ⚠️")
                return

            print("Recurrence updated successfully! ✨")
        else:
            print("Error: That number is not in the list. ⚠️")
    except ValueError:
        print("Invalid input: Please enter a numeric value. ⚠️")

def check_reminders():
    """Display count of overdue tasks."""
    overdue_count = sum(1 for t in tasks if t.get("due_date") and t["due_date"] < datetime.now())
    if overdue_count > 0:
        print(f"\n🔔 ATTENTION: You have {overdue_count} overdue task(s)!")
    else:
        print("\nAll tasks are on track! ✨")

def main_menu():
    """Main application loop."""
    print("\nWelcome to the Todo App! 🙏")

    while True:
        # P3: Global Awareness - Show overdue summary at each menu load
        overdue_count = sum(1 for t in tasks if t.get("due_date") and t["due_date"] < datetime.now() and not t["completed"])
        if overdue_count > 0:
            print(f"\n🔔 ATTENTION: You have {overdue_count} overdue task(s)!")

        print("\n--- MAIN MENU ---")
        print("1. ➕ Add Task")
        print("2. 👁️ View List")
        print("3. 📝 Update Title")
        print("4. 🗑️ Delete Task")
        print("5. ✔️ Toggle Status")
        print("6. 🚩 Set Priority")
        print("7. 🏷️ Manage Tags")
        print("8. 🔍 Search Tasks")
        print("9. 🧪 Filter Tasks")
        print("10. ↕️ Sort View")
        print("11. 📅 Set Due Date")
        print("12. 🔄 Set Recurrence")
        print("13. 🔔 Check Reminders")
        print("14. 🚪 Exit")

        choice = input("\nSelect an option (1-14): ").strip()

        if choice == "1": add_task()
        elif choice == "2": display_tasks()
        elif choice == "3": update_task()
        elif choice == "4": delete_task()
        elif choice == "5": toggle_task()
        elif choice == "6": set_priority()
        elif choice == "7": manage_tags()
        elif choice == "8": search_tasks()
        elif choice == "9": filter_tasks()
        elif choice == "10": sort_tasks()
        elif choice == "11": set_due_date()
        elif choice == "12": set_recurrence()
        elif choice == "13": check_reminders()
        elif choice == "14":
            print("\nGoodbye! See you soon. 👋")
            print("Note: In-memory tasks will be cleared upon exit. ⚠️")
            break
        else:
            print("Invalid choice: Please select an option between 1 and 14. ⚠️")

if __name__ == "__main__":
    main_menu()
