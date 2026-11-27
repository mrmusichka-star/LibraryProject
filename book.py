class Book:
    def __init__(self, title: str, author: str, year: int, is_borrowed: bool = False) -> None:
        self.title = title.strip()
        self.author = author.strip()
        self.year = year
        self.is_borrowed = is_borrowed

    @property
    def status(self) -> str:
        if self.is_borrowed:
            return "выдана"
        return "доступна"

    def __str__(self) -> str:
        return f"«{self.title}» — {self.author} ({self.year}) | Статус: {self.status}"
