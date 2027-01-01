from sqlalchemy import select

from db import SessionLocal
from models import User, Task


def show_tasks(session, current_user):
    stmt = select(Task).where(
        Task.user_id == current_user.user_id
    )

    tasks = session.scalars(stmt).all()

    print(f"\n--- {current_user.full_name}'S TASKS ---")

    for task in tasks:
        status = "[x]" if task.done else "[ ]"
        print(f"{task.task_id}. {status} {task.title}")

def complete_task(session, current_user):
    try:
        task_id = int(input("Enter task ID: "))
    except ValueError:
        print("Please enter a number!")
        return

    task = session.get(Task, task_id)

    if task is None:
        print("Task not found!")
        return

    if task.user_id != current_user.user_id:
        print("You cannot complete another user's task!")
        return

    task.done = True
    session.commit()

    print("Task completed successfully!")
    
def main():
    with SessionLocal() as session:

        # Օգտատիրոջ ընտրություն
        users = session.scalars(select(User)).all()

        print("\n--- USERS ---")

        for user in users:
            print(user.user_id, user.full_name)

        user_id = int(input("Choose your user ID: "))

        current_user = session.get(User, user_id)

        if current_user is None:
            print("User not found!")
            return

        # Մենյու
        while True:
            print("\n===== TASKFLOW =====")
            print("1. Show tasks")
            print("2. Mark task completed")
            print("3. Exit")

            choice = input("Choose: ")

            if choice == "1":
                show_tasks(session, current_user)

            elif choice == "2":
                complete_task(session, current_user)

            elif choice == "3":
                print("Goodbye!")
                break

            else:
                print("Invalid choice!")


if __name__ == "__main__":
    main()