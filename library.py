from book import Book


class Library:
    def __init__(self) -> None:
        self.books: list[Book] = []

    def _find_book(self, title: str) -> Book | None:
        normalized_title = title.strip().lower()
        index = 0
        while index < len(self.books):
            book = self.books[index]
            if book.title.lower() == normalized_title:
                return book
            index += 1
        return None

    def add_book(self, title: str, author: str, year: int) -> Book:
        book = Book(title=title, author=author, year=year)
        self.books.append(book)
        return book

    def show_books(self) -> list[str]:
        result: list[str] = []
        index = 0
        while index < len(self.books):
            result.append(str(self.books[index]))
            index += 1
        return result

    def borrow_book(self, title: str) -> tuple[bool, str]:
        book = self._find_book(title)
        if book is None:
            return False, f"Книга «{title.strip()}» не найдена в библиотеке."
        if book.is_borrowed:
            return False, f"Книга «{book.title}» уже выдана."
        book.is_borrowed = True
        return True, f"Вы взяли книгу «{book.title}»."

    def return_book(self, title: str) -> tuple[bool, str]:
        book = self._find_book(title)
        if book is None:
            return False, f"Книга «{title.strip()}» не найдена в библиотеке."
        if not book.is_borrowed:
            return False, f"Книга «{book.title}» не была выдана и уже доступна."
        book.is_borrowed = False
        return True, f"Книга «{book.title}» возвращена в библиотеку."