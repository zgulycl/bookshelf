from pwdlib import PasswordHash
import random 

from fastapi import FastAPI
from fastapi import HTTPException
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm

from schemas import BookCreate, BookUpdate, BookRead, ProfileCreate, ProfileRead, ProfileUpdate, Login
from database import Base, engine 
from models import Book, Profile
from auth import create_token

from sqlalchemy import select
from sqlalchemy.orm.session import Session

Base.metadata.create_all(engine)
app = FastAPI()
password_hash = PasswordHash.recommended()



#------------------------------------------------------------------------

@app.post("/books")
def add_book(book: BookCreate):
    with Session(engine) as session:
        book_color = random.choice(["book-green", "book-blue", "book-red"])
        book_dict = book.model_dump()
        new_book = Book(**book_dict, color = book_color)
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

#-----------------------------------------------------
    
@app.post("/profile", response_model = ProfileRead)
def create_profile(profile: ProfileCreate):
    with Session(engine) as session: 
        existing_profile = session.scalars(select(Profile)).first()
        if existing_profile is None: 
            prof_dict = profile.model_dump(exclude = {"password"})
            hashed_password = password_hash.hash(profile.password)
            new_profile = Profile(**prof_dict, hashed_password = hashed_password)
            session.add(new_profile)
            session.commit()
            session.refresh(new_profile)
            return new_profile 
        else:
            raise HTTPException(status_code = 409, detail = "Profile already exists")

@app.patch("/profile",response_model = ProfileRead)
def update_profile(profile: ProfileUpdate):
    with Session(engine) as session:
        saved_profile = session.scalars(select(Profile)).first()
        if saved_profile is None: 
            raise HTTPException(status_code = 404, detail = "Profile does not exist")
        changes = profile.model_dump(exclude_unset= True) #Only keep the changed values
        for key, value in changes.items():
            setattr(saved_profile, key, value) #apply them one by one
        session.add(saved_profile)
        session.commit()
        session.refresh(saved_profile)
        return saved_profile 
        
@app.get("/profile", response_model = ProfileRead)
def get_profile():
    with Session(engine) as session:
        profile = session.scalars(select(Profile)).first() #this will change
        if profile is None: 
            raise HTTPException(status_code = 404, detail = "Profile not found")
        return profile 

@app.delete("/profile")
def delete_profile():
    with Session(engine) as session:
        profile = session.scalars(select(Profile)).first()
        if profile is None: 
            raise HTTPException(status_code = 404, detail = "Profile not found")
        session.delete(profile)
        session.commit()
        return "Profile deleted"

#-------------------------------------------------------------------

@app.post("/login")
def check_user(user: Login):
    with Session(engine) as session: 
        saved_user = session.scalars(select(Profile).where(Profile.email == user.email)).first()
        if saved_user is None: 
            raise HTTPException(status_code = 401, detail = "Incorrect password or email")
        valid = password_hash.verify(user.password, saved_user.hashed_password)
        if valid is False:
            raise HTTPException(status_code = 401, detail = "Incorrect password or email")
        token = create_token(saved_user.id)
        return {"access_token": token , "token_type": "bearer"}
            
            
