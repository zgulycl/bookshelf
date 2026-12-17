from pydantic import BaseModel, EmailStr
from datetime import date , datetime 
from typing import Literal



#---------------------------
genre = Literal["Action & Adventure", "Classic","Crime & Mystery", "Fantasy" "Horror","Romance", "Sci-Fi", "Thriller & Suspense", 
     "Danmei", "Baihe", "Manga", "Manhwa", "Manhua", "BL", "GL", "Historical", "Wuxia", "Xianxia", "Xuanhuan"]
# CREATE BOOK 
class BookCreate(BaseModel):
    title: str
    author: str | None = None
    genres: list[genre] = []
    volume: int | None = None 
    series: str | None = None
    start_date: date | None = None
    end_date: date | None = None
    tags: list[str] = []
    notes: str |None = None
    word_count: int | None = None
    page_count: int | None = None 
    show_on_profile: bool = False 
    link: str | None = None

#UPDATE BOOK
class BookUpdate(BaseModel):
    title: str | None = None 
    author: str | None = None
    genres: list[genre] | None = None 
    volume: int | None = None 
    series: str | None = None
    start_date: date | None = None
    end_date: date | None = None
    tags: list[str] | None = None 
    notes: str |None = None
    word_count: int | None = None
    page_count: int | None = None 
    show_on_profile: bool | None = None 
    link: str | None = None
    

#READ BOOK 
class BookRead(BaseModel): 
    id: int 
    title: str 
    author: str | None 
    genres: list[genre] 
    volume: int | None 
    series: str | None 
    start_date: date | None 
    end_date: date | None 
    tags: list[str] 
    notes: str |None 
    word_count: int | None 
    page_count: int | None 
    link: str | None 
    show_on_profile: bool 
    color: str | None 
    file_path: str | None 
    created_at: datetime 

#-------------------------------
#PROFILE CREATE 
class ProfileCreate(BaseModel):
    name: str 
    email: EmailStr 
    password: str

#PROFILE UPDATE
class ProfileUpdate(BaseModel):
    name: str |None = None 
    email: EmailStr |None = None 

#PROFILE READ
class ProfileRead(BaseModel):
    name: str 
    picture_path: str | None 

#--------------------------------

class Login(BaseModel):
    email: EmailStr 
    password: str 
    