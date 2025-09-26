task=[]
def create_task():
    task_name=input("Enter the task name: ")
    task.append(task_name)
    print(f"Task '{task_name}' added.")
def view_task():
    if not task:
        print("No tasks available.")
    else:
        print("Tasks:",task)
def delete_task():
    task_name=input("Enter the task name to delete: ")
    if task_name in task:
        task.remove(task_name)
        print(f"Task '{task_name}' deleted.")
    else:
        print(f"Task '{task_name}' not found.")
def quit_task():
    print("Exiting the to-do list application.")
    exit()
def to_do_list():
    while True:
        print("\nTo-Do List Menu:")
        print("1. Create Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Quit")
        choice = input("Choose an option (1-4): ")
        if choice == '1':
            create_task()
        elif choice == '2':
            view_task()
        elif choice == '3':
            delete_task()
        elif choice == '4':
            quit_task()
        else:
            print("Invalid choice. Please try again.")
to_do_list()
        