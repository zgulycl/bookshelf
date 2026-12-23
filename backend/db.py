import os 


import psycopg
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    return psycopg.connect(os.environ["DATABASE_URL"])

def init_db():
    with get_connection() as conn:
        conn.execute("""
                    CREATE TABLE IF NOT EXISTS users (
                        id         INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY, 
                        name       TEXT NOT NULL,
                        email      TEXT NOT NULL UNIQUE,
                        hashed_password TEXT NOT NULL
                    )
                """)
        conn.execute("""
                    CREATE TABLE IF NOT EXISTS books(
                        id          INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY, 
                        owner_id    INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                        title       TEXT NOT NULL,
                        author      TEXT,
                        genres      TEXT[] NOT NULL DEFAULT '{}'
                                    CHECK (genres <@ ARRAY[
                                               'Action & Adventure', 'Classic', 'Crime & Mystery', 'Fantasy', 'Horror',
                                               'Romance', 'Sci-Fi', 'Thriller & Suspense', 'Danmei', 'Baihe', 'Manga',
                                               'Manhwa', 'Manhua', 'BL', 'GL', 'Historical', 'Wuxia', 'Xianxia', 'Xuanhuan'
                                           ]),
                        volume      INTEGER,
                        series      TEXT,
                        start_date  DATE,
                        end_date    DATE, 
                        tags        TEXT[] NOT NULL DEFAULT '{}',
                        notes       TEXT,
                        created_at  TIMESTAMPTZ NOT NULL DEFAULT now(),
                        word_count  INTEGER,
                        page_count  INTEGER,
                        favorite    BOOL NOT NULL DEFAULT FALSE,
                        color       TEXT NOT NULL
                    )
                """)

