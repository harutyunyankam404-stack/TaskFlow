from sqlalchemy import (
    String, Integer, Boolean, ForeignKey,
    Table, Column
)
from sqlalchemy.orm import Mapped, mapped_column, relationship
from db import Base

task_tags = Table(
    "task_tags",
    Base.metadata,
    Column("task_id", ForeignKey("tasks.task_id"), primary_key=True),
    Column("tag_id", ForeignKey("tags.tag_id"), primary_key=True)
)

class User(Base):
    __tablename__ = "users"

    user_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    full_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    email: Mapped[str] = mapped_column(
        String(150),
        unique=True,
        nullable=False
    )

    tasks: Mapped[list["Task"]] = relationship(
        back_populates="user"
    )


class Task(Base):
    __tablename__ = "tasks"

    task_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    title: Mapped[str] = mapped_column(
        String(200),
        nullable=False
    )

    done: Mapped[bool] = mapped_column(
        Boolean,
        default=False
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.user_id"),
        nullable=False
    )

    user: Mapped["User"] = relationship(
        back_populates="tasks"
    )
    
    tags: Mapped[list["Tag"]] = relationship(
        secondary=task_tags,
        back_populates="tasks"
    )

class Tag(Base):
        __tablename__ = "tags"

        tag_id: Mapped[int] = mapped_column(
            Integer,
            primary_key=True
        )

        name: Mapped[str] = mapped_column(
            String(50),
            unique=True,
            nullable=False
        )

        tasks: Mapped[list["Task"]] = relationship(
            secondary=task_tags,
            back_populates="tags"
        )  