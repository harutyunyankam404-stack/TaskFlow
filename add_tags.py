from db import SessionLocal
from models import Tag, Task

with SessionLocal() as session:
    python_tag = Tag(name="Python")
    database_tag = Tag(name="Database")
    study_tag = Tag(name="Study")

    task = session.get(Task, 1)

    task.tags.append(python_tag)
    task.tags.append(study_tag)

    session.add(database_tag)
    session.commit()

    print("Tags added successfully!")