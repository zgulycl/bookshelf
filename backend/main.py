from fastapi import FastAPI
from fastapi import HTTPException

from schemas import BookCreate, BookUpdate
from database import Base, engine 
from models import Book

from sqlalchemy import select
from sqlalchemy.orm.session import Session



Base.metadata.create_all(engine)
app = FastAPI()

@app.post("/books")
def add_book(book: BookCreate):
    with Session(engine) as session:
        book_dict = book.model_dump()
        new_book = Book(**book_dict)
        session.add(new_book)
        session.commit()
        session.refresh(new_book)
        return new_book 

@app.patch("/books/{id}")
def update_book(id: int , book: BookUpdate):
    with Session(engine) as session:
        saved_book = session.get(Book, id)
        if saved_book is None: 
            raise HTTPException(status_code = 404, detail = "Book not found")
        changes = book.model_dump(exclude_unset= True) #Only keep the changed values
        for key, value in changes.items():
            setattr(saved_book, key, value) #apply them one by one
        session.add(saved_book)
        session.commit()
        session.refresh(saved_book)
        return saved_book 

@app.get("/books")
def get_books():
    with Session(engine) as session: 
        books = session.scalars(select(Book).order_by(Book.created_at)).all()
        return books 
        
@app.get("/books/{id}")
def get_book(id: int):
    with Session(engine) as session:
        book = session.get(Book, id)
        if book is None: 
            raise HTTPException(status_code = 404, detail = "Book not found")
        return book 

@app.delete("/books/{id}")
def delete_book(id: int):
    with Session(engine) as session:
        book = session.get(Book, id)
        if book is None: 
            raise HTTPException(status_code = 404, detail = "Book not found")
        session.delete(book)
        session.commit()
        return "Book deleted"
    
    
    