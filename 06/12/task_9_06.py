class Book:
    next_id = 1

    def __init__(self, title, author, book_id):
        self.title = title
        self.author = author 
        self.book_id = Book.next_id
        Book.next_id += 1

    def __str__(self):
        return f"[{self.book_id}] '{self.title}' - {self.author}"

class Reader:
    next_id = 1

    
    def __init__(self, name):
        self.name = name
        self.reader_id = Reader.next_id
        Reader.next_id += 1 
        self.borrowed_books = []

    def borrow_book(self, book):
        self.borrowed_books.append(book)

    def return_book(self, book):
        if book in self.borrowed_books:
            self.borrowed_books_books.remove(book)

class Library:
    def __init__(self):
        self.books = {}
        self.readers = {}
        self.lent_books = {}

    def add_book(self, book):
        self.books[book.book_id] = book

    def register_reader(self, reader):
        self.readers[reader.reader_id] = reader

    def lent_book(self, book_id, reader_id):
        if book_id not in self.books:
            print(f"Book with ID {book_id} not found in library.")
            return
        if reader_id not in self.readers:
            print(f"Reader with ID {reader_id} not registered.")
            return
        if book_id in self.lent_books:
            print(f"Book '{self.books[book_id].title}' is already lent.")
            return

        reader = self.readers[reader_id]
        book = self.books[book_id]
        reader.return_book(book)
        self.lent_books[book_id] = reader_id
        print(f"Book '{book.title}' lent to {reader.name}.")

    def accept_return(self, book_id, reader_id):
        if book_id in self.lent_books and self.lent_books[book_id] == reader_id:
            reader = self.readers[reader_id]
            book = self.books[book_id]
            reader.return_book(book)
            del self.lent_books[book_id]
            print(f"Book '{book.title}' returned by {reader.name}.")
        else:
            print("Invalid return attempt.")

    def show_available_books(self):
        print("Available books:")
        for book_id, book in self.books.items():
            if book_id not in self.lent_books:
                print(book)

    def show_borrowed_books(self):
        print("Borrowed books:")
        for book_id, reader_id in self.lent_books.items():
            book = self.books[book_id]
            reader = self.readers[reader_id]
            print(f"{book} -> {reader.name}")

def main():

    library = Library()


    book1 = Book("Harry Potter", "J.K. Rowling")
    book2 = Book("1984", "George Orwell")
    book3 = Book("The Hobbit", "J.R.R. Tolkien")
    book4 = Book("The Catcher in the Rye", "J.D. Salinger")

    for book in [book1, book2, book3, book4]:
        library.add_book(book)

    # Реєструємо читачів
    reader1 = Reader("Alice")
    reader2 = Reader("Bob")

    library.register_reader(reader1)
    library.register_reader(reader2)


    library.lend_book(book1.book_id, reader1.reader_id)  # Alice отримує 1 книгу
    library.lend_book(book2.book_id, reader2.reader_id)  # Bob отримує 2 книги
    library.lend_book(book3.book_id, reader2.reader_id)


    library.lend_book(book1.book_id, reader2.reader_id)


    print()
    library.show_available_books()
    print()
    library.show_borrowed_books()
    print()


    library.accept_return(book1.book_id, reader1.reader_id)


    print()
    library.show_available_books()
    print()
    library.show_borrowed_books()

if __name__ == "__main__":
    main()
            