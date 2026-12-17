from sqlalchemy.orm import Mapped, mapped_column
from database import Base
from datetime import date, datetime
from sqlalchemy import ARRAY, DateTime, String, func, ForeignKey

#---------------------------------------------------
# BOOK TABLE
class Book(Base):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(primary_key=True)
    owner_id: Mapped[int] = mapped_column(ForeignKey("owners.id", ondelete="CASCADE"))
    title: Mapped[str]
    author: Mapped[str | None]
    genres: Mapped[list[str]] = mapped_column(ARRAY(String))
    volume: Mapped[int| None]
    series: Mapped[str | None]
    start_date: Mapped[date | None]
    end_date: Mapped[date | None]
    tags: Mapped[list[str]] = mapped_column(ARRAY(String))
    notes: Mapped[str | None]
    word_count: Mapped[int | None]
    page_count: Mapped[int | None]
    created_at:Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    show_on_profile: Mapped[bool] = mapped_column(default=False)
    link: Mapped[str | None]
    file_path: Mapped[str | None]
    color: Mapped[str | None]

#------------------------------------------------------
# PROFILE TABLE
class Profile(Base):
    __tablename__ = "profile"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    picture_path: Mapped[str | None]
    email: Mapped[str] = mapped_column(unique = True)
    hashed_password: Mapped[str]
    
#-----------------------------------------------------
    
    
    