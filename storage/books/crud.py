class BooksStorage:
    def __init__(self):
        self._books = {}
        self._next_id = 1

    def get_all_books(self):
        return list(self._books.values())

    def get_book(self, book_id: int):
        return self._books.get(book_id)

    def create_book(self, book: dict):
        book_id = self._next_id
        self._next_id += 1
        book["id"] = book_id
        self._books[book_id] = book
        return book

    def update_book(self, book_id: int, book_data: dict):
        if book_id not in self._books:
            return None
        self._books[book_id].update(book_data)
        return self._books[book_id]

    def delete_book(self, book_id: int):
        return self._books.pop(book_id, None)