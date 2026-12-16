from fastapi import FastAPI
from schemas import BookCreate 
from database import Base, engine 
from models import Book

Base.metadata.create_all(engine)
app = FastAPI()
books = []


@app.get("/books")
def get_books():
    return books 

@app.post("/books")
def add_book(book: BookCreate):
    books.append(book)
    return book 
