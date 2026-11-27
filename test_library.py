from library import Library


def test_add_book():
    library = Library()
    book = library.add_book("1984", "Джордж Оруэлл", 1949)
    assert len(library.books) == 1
    assert book.title == "1984"
    assert book.author == "Джордж Оруэлл"
    assert book.year == 1949
    assert book.is_borrowed is False
    assert book.status == "доступна"


def test_show_books():
    library = Library()
    library.add_book("Мастер и Маргарита", "Михаил Булгаков", 1967)
    library.add_book("Преступление и наказание", "Фёдор Достоевский", 1866)
    books_list = library.show_books()
    assert len(books_list) == 2
    assert "Мастер и Маргарита" in books_list[0]
    assert "доступна" in books_list[0]
    assert "Преступление и наказание" in books_list[1]


def test_borrow_available_book():
    library = Library()
    book = library.add_book("Дюна", "Фрэнк Герберт", 1965)
    success, message = library.borrow_book("Дюна")
    assert success is True
    assert book.is_borrowed is True
    assert book.status == "выдана"
    assert "Вы взяли книгу" in message


def test_return_borrowed_book():
    library = Library()
    book = library.add_book("Хоббит", "Дж. Р. Р. Толкин", 1937)
    library.borrow_book("Хоббит")
    success, message = library.return_book("Хоббит")
    assert success is True
    assert book.is_borrowed is False
    assert book.status == "доступна"
    assert "возвращена" in message


def test_borrow_already_borrowed_book():
    library = Library()
    library.add_book("Гарри Поттер и философский камень", "Дж. К. Роулинг", 1997)
    library.borrow_book("Гарри Поттер и философский камень")
    success, message = library.borrow_book("Гарри Поттер и философский камень")
    assert success is False
    assert "уже выдана" in message


def test_return_not_borrowed_book_and_missing_book():
    library = Library()
    library.add_book("Солярис", "Станислав Лем", 1961)
    return_not_borrowed, msg_not_borrowed = library.return_book("Солярис")
    borrow_missing, msg_missing = library.borrow_book("Несуществующая книга")
    assert return_not_borrowed is False
    assert "не была выдана" in msg_not_borrowed
    assert borrow_missing is False
    assert "не найдена" in msg_missing