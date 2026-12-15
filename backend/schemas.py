from pydantic import BaseModel
from datetime import date 

class BookCreate(BaseModel):
    title: str
    author: str 
    rating: int | None = None 
    genres: list[str] = []
    volume: int | None = None 
    series: str | None = None
    start_date: date | None = None
    end_date: date | None = None
    tags: list[str] = []
    notes: str |None = None
    word_count: int | None = None
    page_count: int | None = None 
    
    
    