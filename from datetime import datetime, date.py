from datetime import datetime, date
from task import Task


def add_task(task_list, title, due_date=None):
    if isinstance(due_date, str):
        try:
            due_date = datetime.strptime(due_date, "%Y-%m-%d").date()
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD.")
            return

    task = Task(title, due_date)
    task_list.append(task)
    print("Task added successfully.")


def complete_task(task_list, index):
    try:
        task_list[index].completed = True
        print("Task marked as completed.")
    except IndexError:
        print("Invalid task index.")
    except TypeError:
        print("Index must be a number.")


def delete_task(task_list, index):
    try:
        removed_task = task_list.pop(index)
        print(f"Deleted task: {removed_task.title}")
    except IndexError:
        print("Invalid task index.")
    except TypeError:
        print("Index must be a number.")


def list_tasks(task_list):
    if not task_list:
        print("No tasks available.")
        return

    today = date.today()

    for index, task in enumerate(task_list):
        status = "[X]" if task.completed else "[-]"

        due_text = ""

        if task.due_date:
            due_text = f" (due {task.due_date})"

            if task.due_date < today and not task.completed:
                due_text += " OVERDUE"

        print(f"{index}: {status} {task.title}{due_text}")