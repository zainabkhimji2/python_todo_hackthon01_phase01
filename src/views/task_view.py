"""Display functions for the todo application."""

import os
from typing import List, Optional
from src.models.task import Task


def clear_screen():
    """Clear the terminal screen."""
    os.system('clear')


def display_header(title: str):
    """Display a formatted header.

    Args:
        title: Header text to display
    """
    print(f"\n{'=' * 60}")
    print(f"  {title}")
    print(f"{'=' * 60}\n")


def display_main_menu():
    """Display the main menu options."""
    clear_screen()
    display_header("TODO APPLICATION")

    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Update Task")
    print("4. Toggle Task Status")
    print("5. Delete Task")
    print("6. Exit")
    print()


def display_task_list(tasks: List[Task], show_summary: bool = True):
    """Display a formatted list of tasks.

    Args:
        tasks: List of tasks to display
        show_summary: Whether to show task count summary
    """
    if not tasks:
        print("No tasks found. Add a task to get started!\n")
        return

    print(f"\n{'ID':<10} {'Status':<8} {'Title':<30} {'Created':<20}")
    print("-" * 70)

    for task in tasks:
        status_symbol = "✓" if task.is_complete else "○"
        title = task.title[:27] + "..." if len(task.title) > 30 else task.title
        print(f"{task.short_id:<10} {status_symbol:<8} {title:<30} {task.formatted_date:<20}")

    if show_summary:
        total = len(tasks)
        completed = sum(1 for t in tasks if t.is_complete)
        pending = total - completed
        print("-" * 70)
        print(f"Total: {total} | Completed: {completed} | Pending: {pending}\n")
    else:
        print()


def display_task_details(task: Task):
    """Display detailed information about a single task.

    Args:
        task: Task to display
    """
    status_symbol = "✓" if task.is_complete else "○"
    status_text = "Complete" if task.is_complete else "Pending"

    print("\n" + "=" * 60)
    print(f"Task ID: {task.short_id}")
    print(f"Status: {status_symbol} {status_text}")
    print(f"Title: {task.title}")
    if task.description:
        print(f"Description: {task.description}")
    print(f"Created: {task.formatted_date}")
    print("=" * 60 + "\n")


def display_success(message: str):
    """Display a success message.

    Args:
        message: Success message to display
    """
    print(f"\n✓ {message}\n")


def display_error(message: str):
    """Display an error message.

    Args:
        message: Error message to display
    """
    print(f"\n✗ Error: {message}\n")


def display_info(message: str):
    """Display an informational message.

    Args:
        message: Info message to display
    """
    print(f"\nℹ {message}\n")


def get_input(prompt: str, allow_empty: bool = False) -> str:
    """Get user input with validation.

    Args:
        prompt: Prompt text to display
        allow_empty: Whether to allow empty input

    Returns:
        User input (stripped of whitespace)
    """
    while True:
        user_input = input(prompt).strip()

        if not user_input and not allow_empty:
            display_error("Input cannot be empty. Please try again.")
            continue

        return user_input


def get_menu_choice() -> str:
    """Get menu choice from user.

    Returns:
        User's menu choice
    """
    return get_input("Enter your choice (1-6): ", allow_empty=False)


def get_task_id() -> str:
    """Get task ID from user.

    Returns:
        Task ID entered by user
    """
    return get_input("Enter task ID: ", allow_empty=False)


def get_task_title() -> str:
    """Get task title from user.

    Returns:
        Task title entered by user
    """
    return get_input("Enter task title: ", allow_empty=False)


def get_task_description() -> str:
    """Get task description from user (optional).

    Returns:
        Task description entered by user (may be empty)
    """
    return get_input("Enter task description (optional, press Enter to skip): ", allow_empty=True)


def get_confirmation(prompt: str = "Are you sure? (y/n): ") -> bool:
    """Get yes/no confirmation from user.

    Args:
        prompt: Confirmation prompt text

    Returns:
        True if user confirms, False otherwise
    """
    while True:
        response = input(prompt).strip().lower()
        if response in ['y', 'yes']:
            return True
        elif response in ['n', 'no']:
            return False
        else:
            print("Please enter 'y' or 'n'.")


def pause():
    """Pause and wait for user to press Enter."""
    input("\nPress Enter to continue...")


def format_status_symbol(is_complete: bool) -> str:
    """Return status symbol for task.

    Args:
        is_complete: Task completion status

    Returns:
        Status symbol (✓ or ○)
    """
    return "✓" if is_complete else "○"
