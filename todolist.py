from todolist import (
    add_task,
    complete_task,
    delete_task,
    list_tasks,
    save_tasks,
    load_tasks
)


def main():

    # Load saved tasks when the program starts
    tasks = load_tasks("tasks.csv")

    while True:
        print("\n--- TO-DO LIST MENU ---")
        print("(A) Add a new task")
        print("(C) Mark a task as completed")
        print("(D) Delete a task")
        print("(L) List all tasks")
        print("(Q) Quit")

        choice = input("Choose an option: ").strip().upper()

        if choice == "A":
            title = input("Enter task title: ")

            due_date = input(
                "Enter due date (YYYY-MM-DD) "
                "or press Enter for none: "
            ).strip()

            if due_date == "":
                due_date = None

            add_task(tasks, title, due_date)

        elif choice == "C":
            list_tasks(tasks)

            try:
                index = int(
                    input("Enter the task index to complete: ")
                )

                complete_task(tasks, index)

            except ValueError:
                print("Please enter a valid number.")

        elif choice == "D":
            list_tasks(tasks)

            try:
                index = int(
                    input("Enter the task index to delete: ")
                )

                delete_task(tasks, index)

            except ValueError:
                print("Please enter a valid number.")

        elif choice == "L":
            list_tasks(tasks)

        elif choice == "Q":

            save_choice = input(
                "Would you like to save your tasks? (Y/N): "
            ).strip().upper()

            if save_choice == "Y":
                save_tasks(tasks, "tasks.csv")

            print("Goodbye!")
            break

        else:
            print(
                "Invalid option. "
                "Please choose A, C, D, L, or Q."
            )


if __name__ == "__main__":
    main()
    