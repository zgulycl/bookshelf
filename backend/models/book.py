from dataclasses import dataclass
from datetime import date, datetime


@dataclass
class Book:
    id: int 
    owner_id: int 
    title: str
    color: str 
    favorite: bool   
    created_at: datetime 
    author: str | None = None 
    genres: list[str] = []
    volume: int | None = None 
    series: str | None = None
    start_date: date| None = None 
    end_date: date  |None = None 
    tags: list[str] = []
    notes: str | None = None 
    word_count: int | None = None 
    page_count: int | None = None 