from fastapi import APIRouter, HTTPException, Depends
from storage.books import BooksStorage
from dependencies.books import get_books_storage


router = APIRouter()


@router.get("/")
def get_books(storage: BooksStorage = Depends(get_books_storage)):
    return storage.get_all_books()


@router.get("/{book_id}")
def get_book(book_id: int, storage: BooksStorage = Depends(get_books_storage)):
    book = storage.get_book(book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Книга не найдена")
    return book


@router.post("/")
def create_book(book: dict, storage: BooksStorage = Depends(get_books_storage)):
    return storage.create_book(book)


@router.put("/{book_id}")
def update_book(book_id: int, book_data: dict, storage: BooksStorage = Depends(get_books_storage)):
    book = storage.update_book(book_id, book_data)
    if not book:
        raise HTTPException(status_code=404, detail="Книга не найдена")
    return book


@router.delete("/{book_id}")
def delete_book(book_id: int, storage: BooksStorage = Depends(get_books_storage)):
    book = storage.delete_book(book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Книга не найдена")
    return {"message": "Книга удалена"}