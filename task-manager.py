FILENAME = "tasks.txt"

while True:
    print("\nTASK MANAGER")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        try:
            with open(FILENAME, "r") as file:
                tasks = file.readlines()

            if not tasks:
                print("No tasks found.")
            else:
                for i, task in enumerate(tasks, start=1):
                    print(f"{i}. {task.strip()}")
        except FileNotFoundError:
            print("No tasks found.")

    elif choice == "2":
        task = input("Enter a task: ")

        with open(FILENAME, "a") as file:
            file.write(task + "\n")

        print("Task added!")

    elif choice == "3":
        try:
            with open(FILENAME, "r") as file:
                tasks = file.readlines()

            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task.strip()}")

            task_num = int(input("Enter task number to remove: "))

            if 1 <= task_num <= len(tasks):
                tasks.pop(task_num - 1)

                with open(FILENAME, "w") as file:
                    file.writelines(tasks)

                print("Task removed!")
            else:
                print("Invalid task number.")

        except FileNotFoundError:
            print("No tasks found.")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")