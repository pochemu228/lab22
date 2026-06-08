from contextlib import asynccontextmanager
from fastapi import FastAPI
from storage.books import BooksStorage

_books_storage = None


def get_books_storage():
    return _books_storage


@asynccontextmanager
async def lifespan(app: FastAPI):
    global _books_storage
    _books_storage = BooksStorage()
    print("Хранилище книг создано")
    yield
    print("Хранилище книг закрыто")