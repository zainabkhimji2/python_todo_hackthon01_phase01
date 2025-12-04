"""Controller for handling task operations."""

from typing import Optional
from src.models.task import Task, TaskManager
from src.views import task_view


class TaskController:
    """Controller for managing task operations.

    Coordinates between the data model (TaskManager) and the view layer.
    """

    def __init__(self, task_manager: TaskManager):
        """Initialize the controller.

        Args:
            task_manager: TaskManager instance to use
        """
        self.task_manager = task_manager

    def add_task(self) -> None:
        """Handle adding a new task.

        Prompts user for task details and creates a new task.
        """
        try:
            task_view.clear_screen()
            task_view.display_header("ADD NEW TASK")

            # Get task details from user
            title = task_view.get_task_title()
            description = task_view.get_task_description()

            # Create and add the task
            task = Task(title=title, description=description)
            self.task_manager.add(task)

            # Show success message
            task_view.display_success(f"Task '{task.title}' created successfully!")
            task_view.display_info(f"Task ID: {task.short_id}")

        except ValueError as e:
            task_view.display_error(str(e))
        except Exception as e:
            task_view.display_error(f"Failed to add task: {str(e)}")

        task_view.pause()

    def get_all_tasks(self) -> None:
        """Display all tasks.

        Retrieves and displays all tasks in the system.
        """
        try:
            task_view.clear_screen()
            task_view.display_header("ALL TASKS")

            tasks = self.task_manager.get_all()
            task_view.display_task_list(tasks, show_summary=True)

        except Exception as e:
            task_view.display_error(f"Failed to retrieve tasks: {str(e)}")

        task_view.pause()

    def update_task(self) -> None:
        """Handle updating an existing task.

        Prompts user for task ID and new details, then updates the task.
        """
        try:
            task_view.clear_screen()
            task_view.display_header("UPDATE TASK")

            # Get task ID
            task_id = task_view.get_task_id()

            # Check if task exists
            task = self.task_manager.get(task_id)
            if not task:
                task_view.display_error(f"Task with ID '{task_id}' not found.")
                task_view.pause()
                return

            # Show current task details
            task_view.display_task_details(task)

            # Get new details
            print("Enter new details (press Enter to keep current value):\n")
            new_title = input(f"Title [{task.title}]: ").strip()
            new_description = input(f"Description [{task.description}]: ").strip()

            # Update only if new values provided
            title = new_title if new_title else None
            description = new_description if new_description else None

            if not title and not description:
                task_view.display_info("No changes made.")
                task_view.pause()
                return

            # Update the task
            self.task_manager.update(task_id, title=title, description=description)
            task_view.display_success(f"Task '{task.short_id}' updated successfully!")

        except ValueError as e:
            task_view.display_error(str(e))
        except Exception as e:
            task_view.display_error(f"Failed to update task: {str(e)}")

        task_view.pause()

    def toggle_complete_task(self) -> None:
        """Handle toggling a task's completion status.

        Prompts user for task ID and toggles its status.
        """
        try:
            task_view.clear_screen()
            task_view.display_header("TOGGLE TASK STATUS")

            # Get task ID
            task_id = task_view.get_task_id()

            # Check if task exists
            task = self.task_manager.get(task_id)
            if not task:
                task_view.display_error(f"Task with ID '{task_id}' not found.")
                task_view.pause()
                return

            # Show current task
            task_view.display_task_details(task)

            # Toggle status
            old_status = "complete" if task.is_complete else "pending"
            self.task_manager.toggle_complete(task_id)
            new_status = "complete" if task.is_complete else "pending"

            task_view.display_success(
                f"Task '{task.short_id}' status changed from '{old_status}' to '{new_status}'!"
            )

        except ValueError as e:
            task_view.display_error(str(e))
        except Exception as e:
            task_view.display_error(f"Failed to toggle task status: {str(e)}")

        task_view.pause()

    def delete_task(self) -> None:
        """Handle deleting a task.

        Prompts user for task ID and confirmation, then deletes the task.
        """
        try:
            task_view.clear_screen()
            task_view.display_header("DELETE TASK")

            # Get task ID
            task_id = task_view.get_task_id()

            # Check if task exists
            task = self.task_manager.get(task_id)
            if not task:
                task_view.display_error(f"Task with ID '{task_id}' not found.")
                task_view.pause()
                return

            # Show task details
            task_view.display_task_details(task)

            # Confirm deletion
            if not task_view.get_confirmation(f"Delete task '{task.title}'? (y/n): "):
                task_view.display_info("Deletion cancelled.")
                task_view.pause()
                return

            # Delete the task
            deleted_task = self.task_manager.delete(task_id)
            task_view.display_success(f"Task '{deleted_task.title}' deleted successfully!")

        except ValueError as e:
            task_view.display_error(str(e))
        except Exception as e:
            task_view.display_error(f"Failed to delete task: {str(e)}")

        task_view.pause()
