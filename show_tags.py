from db import SessionLocal
from models import Task

with SessionLocal() as session:
    tasks = session.query(Task).all()

    for task in tasks:
        print(f"\nTask: {task.title}")

        for tag in task.tags:
            print(f"  Tag: {tag.name}")