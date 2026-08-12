import json
from pathlib import Path
DATA_FILE = Path("tasks.json")
def read_task_data():
    """Retrieve saved tasks, or return an empty collection if unavailable."""
    if not DATA_FILE.is_file():
        return []
    try:
        stored_data = DATA_FILE.read_text(encoding="utf-8")
        tasks = json.loads(stored_data)
        return tasks if isinstance(tasks, list) else []
    except (json.JSONDecodeError, OSError):
        return []
def write_task_data(tasks):
    """Store the current task collection in JSON format."""
    DATA_FILE.write_text(
        json.dumps(tasks, indent=4),
        encoding="utf-8"
    )
def create_task(task_list):
    """Create and save a new task."""
    task_name = input("\nTask description: ").strip()
    if len(task_name) == 0:
        print("A task description is required.")
        return
    new_item = {
        "title": task_name,
        "completed": False
    }
    task_list.append(new_item)
    write_task_data(task_list)
    print("✓ New task saved.")
def display_tasks(task_list):
    """Show all currently stored tasks."""
    if not task_list:
        print("\nYour task list is empty.")
        return False
    print("\n--- YOUR TASKS ---")
    for position, item in enumerate(task_list, 1):
        marker = "[x]" if item.get("completed", False) else "[ ]"
        print(f"{position}. {marker} {item.get('title', 'Untitled')}")
    return True
def finish_task(task_list):
    """Change a selected task to the completed state."""
    if not display_tasks(task_list):
        return
    selection = input("\nTask number to complete: ").strip()
    if not selection.isdigit():
        print("Enter a task number using digits.")
        return
    task_index = int(selection) - 1
    if not 0 <= task_index < len(task_list):
        print("That task number is not available.")
        return
    if task_list[task_index].get("completed", False):
        print("This task is already completed.")
        return
    task_list[task_index]["completed"] = True
    write_task_data(task_list)
    print("✓ Task completed.")
def remove_task(task_list):
    """Remove a selected task from the list."""
    if not display_tasks(task_list):
        return
    selection = input("\nTask number to remove: ").strip()
    if not selection.isdigit():
        print("Enter a task number using digits.")
        return
    task_index = int(selection) - 1
    if not 0 <= task_index < len(task_list):
        print("That task number is not available.")
        return
    removed_task = task_list.pop(task_index)
    write_task_data(task_list)
    print(f"✓ Removed: {removed_task.get('title', 'Untitled')}")
def show_menu():
    """Display the application's command menu."""
    print("\n" + "=" * 28)
    print("       TASK MANAGER")
    print("=" * 28)
    print("1. Create task")
    print("2. Show tasks")
    print("3. Complete task")
    print("4. Remove task")
    print("5. Quit")
    print("=" * 28)
def run_application():
    """Run the task manager until the user chooses to quit."""
    task_list = read_task_data()
    while True:
        show_menu()
        command = input("Select an option: ").strip()
        actions = {
            "1": create_task,
            "2": display_tasks,
            "3": finish_task,
            "4": remove_task
        }
        if command in actions:
            actions[command](task_list)
        elif command == "5":
            print("\nThanks for using Task Manager.")
            break
        else:
            print("\nUnknown option. Choose a number from 1 to 5.")
if __name__ == "__main__":
    run_application()
