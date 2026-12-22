from pwdlib import PasswordHash
import random 

from fastapi import FastAPI, HTTPException, Depends
from schemas import BookCreate, BookUpdate, Login, UserCreate, UserUpdate, UserRead
from database import Base, engine 
from models import Book, User
from auth import create_token, get_current_user

from sqlalchemy import select
from sqlalchemy.orm.session import Session

Base.metadata.create_all(engine)
app = FastAPI()
password_hash = PasswordHash.recommended()



#------------------------------------------------------------------------

@app.post("/books")
def add_book(book: BookCreate, current_user = Depends(get_current_user)):
    with Session(engine) as session:
        book_color = random.choice(["book-green", "book-blue", "book-red"])
        book_dict = book.model_dump()
        new_book = Book(**book_dict, color = book_color, owner_id = current_user.id)
        session.add(new_book)
        session.commit()
        session.refresh(new_book)
        return new_book 

@app.patch("/books/{id}")
def update_book(id: int , book: BookUpdate, current_user = Depends(get_current_user)):
    with Session(engine) as session:
        saved_book = session.scalars(select(Book).where(Book.id == id ,Book.owner_id == current_user.id)).first()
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
def get_books(current_user = Depends(get_current_user)):
    with Session(engine) as session: 
        books = session.scalars(select(Book).where(Book.owner_id == current_user.id).order_by(Book.created_at)).all()
        return books 
        
@app.get("/books/{id}")
def get_book(id: int, current_user = Depends(get_current_user)):
    with Session(engine) as session:
        book = session.scalars(select(Book).where(Book.id == id ,Book.owner_id == current_user.id)).first()
        if book is None: 
            raise HTTPException(status_code = 404, detail = "Book not found")
        return book 

@app.delete("/books/{id}")
def delete_book(id: int, current_user = Depends(get_current_user)):
    with Session(engine) as session:
        book = session.scalars(select(Book).where(Book.id == id ,Book.owner_id == current_user.id)).first()
        if book is None: 
            raise HTTPException(status_code = 404, detail = "Book not found")
        session.delete(book)
        session.commit()
        return "Book deleted"

#-----------------------------------------------------
    
@app.post("/user", response_model = UserRead)
def create_profile(user: UserCreate):
    with Session(engine) as session: 
        existing_profile = session.scalars(select(User).where(User.email == user.email)).first()
        if existing_profile is not None: 
            raise HTTPException(status_code = 409, detail = "Email is in use")
        else:
            prof_dict = user.model_dump(exclude = {"password"})
            hashed_password = password_hash.hash(user.password)
            new_user = User(**prof_dict, hashed_password = hashed_password)
            session.add(new_user)
            session.commit()
            session.refresh(new_user)
            return new_user 

@app.patch("/user",response_model = UserRead)
def update_profile(user: UserUpdate, current_user = Depends(get_current_user)):
    with Session(engine) as session:
        saved_user = session.scalars(select(User).where(User.id == current_user.id)).first()
        if saved_user is None: 
            raise HTTPException(status_code = 404, detail = "User does not exist")
        email_owner = session.scalars(select(User).where(User.email == user.email, User.id != current_user.id)).first()
        if email_owner is not None:
            raise HTTPException(status_code = 409, detail = "Email is in use")
        changes = user.model_dump(exclude_unset= True) #Only keep the changed values
        for key, value in changes.items():
            setattr(saved_user, key, value) #apply them one by one
        session.add(saved_user)
        session.commit()
        session.refresh(saved_user)
        return saved_user
        
@app.get("/user", response_model = UserRead)
def get_profile(current_user = Depends(get_current_user)):
    return current_user 

@app.delete("/user")
def delete_profile(current_user = Depends(get_current_user)):
    with Session(engine) as session:
        user = session.scalars(select(User).where(User.id == current_user.id)).first()
        if user is None: 
            raise HTTPException(status_code = 404, detail = "User not found")
        session.delete(user)
        session.commit()
        return "User deleted"

#-------------------------------------------------------------------

@app.post("/login")
def check_user(user: Login):
    with Session(engine) as session: 
        saved_user = session.scalars(select(User).where(User.email == user.email)).first()
        if saved_user is None: 
            raise HTTPException(status_code = 401, detail = "Incorrect password or email")
        valid = password_hash.verify(user.password, saved_user.hashed_password)
        if valid is False:
            raise HTTPException(status_code = 401, detail = "Incorrect password or email")
        token = create_token(saved_user.id)
        return {"access_token": token , "token_type": "bearer"}
            
            
