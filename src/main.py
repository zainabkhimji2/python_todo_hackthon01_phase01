"""Main entry point for the todo application."""

import sys
from src.models.task import TaskManager
from src.controllers.task_controller import TaskController
from src.views import task_view


def main():
    """Main application entry point.

    Initializes the application and runs the main menu loop.
    """
    # Initialize the task manager and controller
    task_manager = TaskManager()
    controller = TaskController(task_manager)

    # Menu action mapping
    menu_actions = {
        '1': controller.add_task,
        '2': controller.get_all_tasks,
        '3': controller.update_task,
        '4': controller.toggle_complete_task,
        '5': controller.delete_task,
        '6': exit_application
    }

    # Main application loop
    while True:
        try:
            # Display menu and get user choice
            task_view.display_main_menu()
            choice = task_view.get_menu_choice()

            # Handle menu selection
            if choice in menu_actions:
                if choice == '6':
                    menu_actions[choice]()
                    break
                else:
                    menu_actions[choice]()
            else:
                task_view.display_error(f"Invalid choice '{choice}'. Please enter a number between 1 and 6.")
                task_view.pause()

        except KeyboardInterrupt:
            # Handle Ctrl+C gracefully
            print("\n")
            if task_view.get_confirmation("Do you want to exit? (y/n): "):
                exit_application()
                break
            else:
                continue

        except Exception as e:
            # Catch-all for unexpected errors
            task_view.display_error(f"An unexpected error occurred: {str(e)}")
            task_view.display_info("Please try again or contact support if the problem persists.")
            task_view.pause()


def exit_application():
    """Handle application exit gracefully."""
    task_view.clear_screen()
    task_view.display_header("GOODBYE!")
    print("Thank you for using the Todo Application!")
    print("All tasks from this session have been cleared.\n")
    sys.exit(0)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\nFatal error: {str(e)}")
        print("The application will now exit.\n")
        sys.exit(1)
