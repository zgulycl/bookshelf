from dataclasses import asdict
import random

from psycopg.rows import class_row

from db import get_connection
from dto.book import BookCreate, BookUpdate
from models.book import Book

class BookNotFoundError(Exception):
    pass

class BookService: 
    def find_book(self, conn, book_id: int, owner_id: int) -> Book:
            with conn.cursor(row_factory=class_row(Book)) as cur:
                book = cur.execute(
                    "SELECT * FROM books WHERE id = %s AND owner_id = %s",
                    (book_id, owner_id),
                ).fetchone()
            if book is None:
                raise BookNotFoundError()
            return book
    
    def create_book(self, book: BookCreate, owner_id: int) -> Book:
        color = random.choice(["book-green", "book-blue", "book-red"])
        with get_connection() as conn: 
            with conn.cursor(row_factory= class_row(Book)) as cur: 
                new_book = cur.execute(
                               """
                               INSERT INTO books (
                                   owner_id, title, author, genres, volume, series, start_date,
                                   end_date, tags, notes, word_count, page_count, favorite, color
                               )
                               VALUES (
                                   %(owner_id)s, %(title)s, %(author)s, %(genres)s, %(volume)s,
                                   %(series)s, %(start_date)s, %(end_date)s, %(tags)s, %(notes)s,
                                   %(word_count)s, %(page_count)s, %(favorite)s, %(color)s
                               )
                               RETURNING *
                               """,
                               {**book.model_dump(), "owner_id": owner_id, "color": color},
                           ).fetchone()
                assert new_book is not None
                return new_book

    def update_book(self, book: BookUpdate, book_id: int, owner_id: int) -> Book:
        with get_connection() as conn:
            with conn.cursor(row_factory=class_row(Book)) as cur:
                saved_book = self.find_book(conn, book_id, owner_id)
                changes = book.model_dump(exclude_unset=True)
                updated_book = cur.execute(
                    """
                    UPDATE books
                    SET title = %(title)s, author = %(author)s, genres = %(genres)s,
                        volume = %(volume)s, series = %(series)s,
                        start_date = %(start_date)s, end_date = %(end_date)s,
                        tags = %(tags)s, notes = %(notes)s,
                        word_count = %(word_count)s, page_count = %(page_count)s,
                        favorite = %(favorite)s
                    WHERE id = %(id)s AND owner_id = %(owner_id)s
                    RETURNING *
                    """,
                    {**asdict(saved_book), **changes},
                ).fetchone()
                assert updated_book is not None
                return updated_book

    def get_book(self, book_id: int, owner_id: int) -> Book:
        with get_connection() as conn:
            return self.find_book(conn, book_id, owner_id)

    def get_books(self, owner_id: int) -> list[Book]:
        with get_connection() as conn:
            with conn.cursor(row_factory=class_row(Book)) as cur:
                return cur.execute(
                    "SELECT * FROM books WHERE owner_id = %s ORDER BY created_at DESC",
                    (owner_id,),
                ).fetchall()
    
    def delete_book(self, book_id: int, owner_id: int) -> None:
        with get_connection() as conn:
            self.find_book(conn, book_id, owner_id)
            conn.execute(
                "DELETE FROM books WHERE id = %s AND owner_id = %s",
                (book_id, owner_id),
            )

                