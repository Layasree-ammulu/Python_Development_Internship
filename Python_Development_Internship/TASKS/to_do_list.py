# To-Do List Application

tasks = {}   # Dictionary to store tasks
task_id = 1  # Unique task number

while True:
    print("\n--- TO-DO LIST MENU ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    # Add Task
    if choice == '1':
        description = input("Enter task description: ")
        tasks[task_id] = {"description": description, "completed": False}
        print("Task added successfully!")
        task_id += 1

    # View Tasks
    elif choice == '2':
        if not tasks:
            print("No tasks available.")
        else:
            print("\nYour Tasks:")
            for id, task in tasks.items():
                status = "Completed" if task["completed"] else "Pending"
                print(f"{id}. {task['description']} - {status}")

    # Mark Task as Completed
    elif choice == '3':
        task_number = int(input("Enter task number to mark completed: "))
        if task_number in tasks:
            tasks[task_number]["completed"] = True
            print("Task marked as completed!")
        else:
            print("Invalid task number.")

    # Exit
    elif choice == '4':
        print("Exiting To-Do List. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")
