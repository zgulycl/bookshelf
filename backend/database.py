import os

from dotenv import load_dotenv #reads env file 
from sqlalchemy import create_engine #connection to database
from sqlalchemy.orm import DeclarativeBase, sessionmaker #makes a sesson, one short conversation with database

load_dotenv()

engine = create_engine(os.environ["DATABASE_URL"])
SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase): #what will tables built on 
    pass