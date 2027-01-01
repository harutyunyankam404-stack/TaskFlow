# TaskFlow

**TaskFlow** is a task management application developed with Python, SQLAlchemy ORM, and PostgreSQL.

The project demonstrates database management, ORM relationships, and basic backend application functionality.

## Features

- Manage users and their tasks.
- Display tasks belonging to a selected user.
- Mark tasks as completed.
- Persist task changes in PostgreSQL.
- Implement One-to-Many relationships between users and tasks.
- Implement Many-to-Many relationships between tasks and tags.
- Prevent duplicate user emails and tag names using UNIQUE constraints.
- Organize tasks using tags.

## Technologies

- Python 3.10+
- PostgreSQL 14+
- SQLAlchemy 2.0
- psycopg2-binary
- Git and GitHub

## Project Structure

```text
TaskFlow/
├── .gitignore
├── db.py
├── models.py
├── main.py
├── seed.py
├── add_tags.py
├── show_tags.py
├── requirements.txt
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/harutyunyankam404-stack/TaskFlow.git
cd TaskFlow
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Database Setup

1. Install and start PostgreSQL.
2. Create a database named `taskflow_db`.
3. Configure the database connection in `db.py` using your PostgreSQL credentials.

Create the database tables:

```bash
python -c 'from db import Base, engine; import models; Base.metadata.create_all(engine)'
```

## Run the Application

Start the application:

```bash
python main.py
```

## Database Models

The project contains three main models:

- **User** – stores user information.
- **Task** – stores tasks and their completion status.
- **Tag** – stores task categories or labels.

The `task_tags` association table connects tasks and tags.

## Database Relationships

### One-to-Many

One user can have multiple tasks.

### Many-to-Many

- One task can have multiple tags.
- One tag can belong to multiple tasks.

## Learning Objectives

This project demonstrates practical knowledge of:

- Python programming.
- SQLAlchemy ORM.
- PostgreSQL database integration.
- Database relationships.
- CRUD operations.
- Git and GitHub version control.

## Author

Developed as a Python Backend and SQLAlchemy ORM learning project.