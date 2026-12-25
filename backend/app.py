from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(title = "BOOKSHELF API")

app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"http://(localhost|127\.0\.0\.1)(:\d+)?",
    allow_methods=["*"],
    allow_headers=["*"],
)