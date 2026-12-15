from sqlalchemy.orm import Mapped, mapped_column

from database import Base
from datetime import date 
from sqlalchemy import ARRAY, String

class Book(Base):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    author: Mapped[str]
    rating: Mapped[int | None]
    genres: Mapped[list[str]] = mapped_column(ARRAY(String))
    volume: Mapped[int| None]
    series: Mapped[str | None]
    start_date: Mapped[date | None]
    end_date: Mapped[date | None]
    tags: Mapped[list[str]] = mapped_column(ARRAY(String))
    notes: Mapped[str | None]
    word_count: Mapped[int | None]
    page_count: Mapped[int | None]