from db import SessionLocal
from models import User, Task

with SessionLocal() as session:

    user2 = User(
        full_name="Aram",
        email="aram@gmail.com"
    )

    task3 = Task(
        title="Learn Django",
        user=user2
    )

    session.add(user2)
    session.add(task3)

    session.commit()

    print("Aram added successfully!")