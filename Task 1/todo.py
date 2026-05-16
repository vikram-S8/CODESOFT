# TO-DO LIST APPLICATION

tasks = []

# Function to display menu
def show_menu():
    print("\n===== TO-DO LIST MENU =====")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")


# Function to view tasks
def view_tasks():
    if len(tasks) == 0:
        print("\nNo tasks available.")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")


# Function to add task
def add_task():
    task = input("\nEnter new task: ")
    tasks.append(task)
    print("Task added successfully!")


# Function to update task
def update_task():
    view_tasks()

    if len(tasks) == 0:
        return

    try:
        task_no = int(input("\nEnter task number to update: "))

        if 1 <= task_no <= len(tasks):
            new_task = input("Enter updated task: ")
            tasks[task_no - 1] = new_task
            print("Task updated successfully!")
        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")


# Function to delete task
def delete_task():
    view_tasks()

    if len(tasks) == 0:
        return

    try:
        task_no = int(input("\nEnter task number to delete: "))

        if 1 <= task_no <= len(tasks):
            removed_task = tasks.pop(task_no - 1)
            print(f"Task '{removed_task}' deleted successfully!")
        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")


# Main program loop
while True:
    show_menu()

    choice = input("\nEnter your choice: ")

    if choice == "1":
        view_tasks()

    elif choice == "2":
        add_task()

    elif choice == "3":
        update_task()

    elif choice == "4":
        delete_task()

    elif choice == "5":
        print("\nExiting To-Do List Application...")
        print("Thank you!")
        break

    else:
        print("Invalid choice. Please try again.")