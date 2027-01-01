# TaskFlow

TaskFlow is a task management application built with Python, SQLAlchemy ORM, and PostgreSQL.

## Features

- Manage users and their tasks.
- Display tasks for the selected user.
- Mark tasks as completed.
- Save task changes in PostgreSQL.
- Connect users with tasks using a One-to-Many relationship.
- Organize tasks with tags using a Many-to-Many relationship.
- Prevent duplicate user emails and tag names.

## Technologies

- Python 3.10+
- PostgreSQL
- SQLAlchemy 2.0
- psycopg2

## Requirements

- Python 3.10+
- PostgreSQL 14+
- SQLAlchemy
- psycopg2-binary

## Installation

Clone or download the project.

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install SQLAlchemy psycopg2-binary
```

## Database Setup

Create a PostgreSQL database named `taskflow_db`.

Configure the database connection in `db.py` using your PostgreSQL credentials.

Create the database tables:

```bash
python -c 'from db import Base, engine; import models; Base.metadata.create_all(engine)'
```

## Run the Application

From the project directory, run:

```bash
python main.py
```

## Project Structure

```text
taskflow/
├── .venv/
├── db.py
├── models.py
├── main.py
├── seed.py
├── add_tags.py
├── show_tags.py
└── README.md
```

## Database Models

- **User**: stores user information.
- **Task**: stores tasks belonging to users.
- **Tag**: stores task labels.
- **task_tags**: association table connecting tasks and tags.

## Relationships

- One User can have multiple Tasks.
- One Task can have multiple Tags.
- One Tag can belong to multiple Tasks.

## Author

TaskFlow project developed as a Python and SQLAlchemy ORM learning project.
