from library import Library


def read_year() -> int | None:
    raw_year = input("Введите год выпуска: ").strip()
    try:
        year = int(raw_year)
    except ValueError:
        print("Ошибка: год выпуска должен быть целым числом.")
        return None
    if year <= 0 or year > 2026:
        print("Ошибка: укажите корректный год выпуска.")
        return None
    return year


def print_menu() -> None:
    print("\n===== МОЯ БИБЛИОТЕКА =====")
    print("1. Добавить книгу")
    print("2. Показать все книги")
    print("3. Взять книгу")
    print("4. Вернуть книгу")
    print("5. Выход")


def main() -> None:
    library = Library()
    while True:
        print_menu()
        choice = input("Выберите пункт меню (1-5): ").strip()
        if choice == "1":
            title = input("Введите название книги: ").strip()
            author = input("Введите автора книги: ").strip()
            year = read_year()
            if not title or not author:
                print("Ошибка: название и автор не могут быть пустыми.")
                continue
            if year is None:
                continue
            book = library.add_book(title, author, year)
            print(f"Книга добавлена: {book}")
        elif choice == "2":
            books_info = library.show_books()
            if not books_info:
                print("Библиотека пока пуста.")
            else:
                print("\nСписок книг:")
                index = 0
                while index < len(books_info):
                    print(f"{index + 1}. {books_info[index]}")
                    index += 1
        elif choice == "3":
            title = input("Введите название книги, которую хотите взять: ").strip()
            _, message = library.borrow_book(title)
            print(message)
        elif choice == "4":
            title = input("Введите название книги, которую хотите вернуть: ").strip()
            _, message = library.return_book(title)
            print(message)
        elif choice == "5":
            print("Выход из программы. До встречи!")
            break
        else:
            print("Неверный выбор. Введите число от 1 до 5.")


if __name__ == "__main__":
    main()