from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# Տվյալների բազայի հասցեն
DATABASE_URL = "postgresql+psycopg2://kamo@/taskflow_db"

# Ստեղծում ենք Engine
engine = create_engine(DATABASE_URL, echo=True)


# Բոլոր Model-ների հիմքը
class Base(DeclarativeBase):
    pass


# Ստեղծում ենք Session
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)