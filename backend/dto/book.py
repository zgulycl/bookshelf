from pydantic import BaseModel, ConfigDict

from datetime import date , datetime 
from typing import Literal

genre = Literal["Action & Adventure", "Classic","Crime & Mystery", "Fantasy", "Horror","Romance", "Sci-Fi", "Thriller & Suspense", 
     "Danmei", "Baihe", "Manga", "Manhwa", "Manhua", "BL", "GL", "Historical", "Wuxia", "Xianxia", "Xuanhuan"]

#------------------------------------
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
    favorite: bool = False 
    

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
    favorite: bool | None = None 
   
#READ BOOK 
class BookRead(BaseModel): 
    model_config = ConfigDict(from_attributes=True)
    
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
    favorite: bool 
    created_at: datetime 