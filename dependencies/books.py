from storage.books import BooksStorage


def get_books_storage() -> BooksStorage:
    from applifespan import get_books_storage as get_global_storage
    return get_global_storage()