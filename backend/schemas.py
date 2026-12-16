from pydantic import BaseModel
from datetime import date 


#---------------------------
# BOOKCREATE SCHEMA
class BookCreate(BaseModel):
    title: str
    author: str | None = None
    genres: list[str] = []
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
    color: str | None = None   

#-------------------------------
   
    