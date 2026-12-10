
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
Database_URL = "mysql+pymysql://root:Shweta%40123@localhost:3306/employeedb"
engine = create_engine(Database_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()
