tasks = []

while True:
    print("\n📌 TO-DO LIST MENU")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter a new task: ")
        tasks.append(task)
        print("Task added!")

    elif choice == "2":
        if not tasks:
            print("No tasks available.")
        else:
            print("\nYour Tasks:")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")

    elif choice == "3":
        if not tasks:
            print("No tasks to delete.")
        else:
            print("\nSelect a task to delete:")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")
            
            delete_index = int(input("Enter task number: ")) - 1

            if 0 <= delete_index < len(tasks):
                removed = tasks.pop(delete_index)
                print(f"Deleted: {removed}")
            else:
                print("Invalid task number.")

    elif choice == "4":
        print("Exiting... Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")
