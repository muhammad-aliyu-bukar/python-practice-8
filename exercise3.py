class Book:
    def __init__(self, title: str, author: str, available: bool = True):
        self.title = title
        self.author = author
        self.available = available

    def __str__(self):
        status = "Available" if self.available else "Borrowed"
        return f"{self.title} by {self.author} ({status})"

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book: Book):
        self.books.append(book)
        print(f"Added book: {book.title} by {book.author}")

    def borrow(self, title: str):
        for book in self.books:
            if book.title.lower() == title.lower():
                if book.available:
                    book.available = False
                    print(f"Borrowing {book.title}...")
                    return True
                else:
                    print(f"'{book.title}' is already borrowed.")
                    return False
        print(f"'{title}' not found in library.")
        return False

    def list_available(self):
        print("Books available now:")
        for book in self.books:
            if book.available:
                print(f"- {book.title} by {book.author}")

lib = Library()
lib.add_book(Book("1984", "George Orwell"))
lib.add_book(Book("Brave New World", "Aldous Huxley"))
print("\nBooks in library:\n")
for b in lib.books:
    print("-", b.title, "by", b.author)
lib.borrow("1984")
print()
lib.list_available()