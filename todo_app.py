# Step 1: Define a Task class with necessary attributes.
class Task:
    """
    Represents a single task in the to-do list.
    Each task has a description and a completion status.
    """
    def __init__(self, description, is_completed=False):
        self.description = description
        self.is_completed = is_completed

    def __str__(self):
        """
        Returns a string representation of the task,
        which is useful for displaying it to the user.
        """
        status = "✓" if self.is_completed else "✗"
        return f"[{status}] {self.description}"

# --- Global list to store all task objects ---
tasks = []

# Step 2: Implement functionality to create a new task.
def create_task():
    """
    Prompts the user for a task description and adds a new task to the list.
    """
    print("\n--- Add a New Task ---")
    description = input("Enter the task description: ")
    if description:
        new_task = Task(description)
        tasks.append(new_task)
        print(f"✅ Task '{description}' added successfully!")
    else:
        print("⚠️ Task description cannot be empty.")

# Step 3: Develop a method to read and display all tasks.
def read_tasks():
    """
    Displays all current tasks with their index and status.
    """
    print("\n--- Your To-Do List ---")
    if not tasks:
        print("Your to-do list is empty. Add a task to get started!")
    else:
        # Enumerate provides both the index and the item
        for idx, task in enumerate(tasks):
            print(f"{idx + 1}. {task}")
    print("----------------------")

# Step 4: Allow users to update task details.
def update_task():
    """
    Allows a user to either mark a task as complete/incomplete or edit its description.
    """
    read_tasks() # Show tasks first so the user can pick one
    if not tasks:
        return # Exit if there are no tasks to update

    try:
        task_num = int(input("Enter the number of the task to update: "))
        if 1 <= task_num <= len(tasks):
            task_to_update = tasks[task_num - 1]
            
            print("\nWhat would you like to do?")
            print("1. Mark as complete/incomplete")
            print("2. Edit description")
            choice = input("Enter your choice (1 or 2): ")

            if choice == '1':
                # Toggle the completion status
                task_to_update.is_completed = not task_to_update.is_completed
                print(f"✅ Task {task_num} status updated successfully!")
            elif choice == '2':
                new_description = input("Enter the new description: ")
                if new_description:
                    task_to_update.description = new_description
                    print(f"✅ Task {task_num} description updated successfully!")
                else:
                    print("⚠️ Description cannot be empty.")
            else:
                print("⚠️ Invalid choice. Returning to main menu.")

        else:
            print("⚠️ Invalid task number.")
    except ValueError:
        print("⚠️ Please enter a valid number.")

# Step 5: Provide an option to delete tasks.
def delete_task():
    """
    Deletes a task from the list based on its index.
    """
    read_tasks() # Show tasks first so the user can pick one
    if not tasks:
        return # Exit if there are no tasks to delete

    try:
        task_num = int(input("Enter the number of the task to delete: "))
        if 1 <= task_num <= len(tasks):
            # We subtract 1 because list indices start at 0
            removed_task = tasks.pop(task_num - 1)
            print(f"🗑️ Task '{removed_task.description}' deleted successfully!")
        else:
            print("⚠️ Invalid task number.")
    except ValueError:
        print("⚠️ Please enter a valid number.")

def main_menu():
    """
    Displays the main menu and handles user input for navigation.
    """
    while True:
        print("\n===== To-Do List Application =====")
        print("1. Add a new task (Create)")
        print("2. View all tasks (Read)")
        print("3. Update a task (Update)")
        print("4. Delete a task (Delete)")
        print("5. Exit")
        print("==================================")
        
        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            create_task()
        elif choice == '2':
            read_tasks()
        elif choice == '3':
            update_task()
        elif choice == '4':
            delete_task()
        elif choice == '5':
            print("👋 Thank you for using the To-Do List Application. Goodbye!")
            break
        else:
            print("⚠️ Invalid choice. Please enter a number between 1 and 5.")

# --- Start the Application ---
if __name__ == "__main__":
    main_menu()
