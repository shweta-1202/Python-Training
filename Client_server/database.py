from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker, declarative_base

Database_URL = URL.create(
    drivername="mysql+pymysql",
    username="root",
    password="Shweta@123",
    host="localhost",
    port=3306,
    database="university_db"
)

engine = create_engine(Database_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()