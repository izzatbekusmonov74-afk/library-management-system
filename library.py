class Library:
    def __init__(self):
        self.books = []
    def add_book(self, book):
        self.books.append(book)
    # def showing all books
   
    def show_books(self):
        if not self.books:
            print("No books available")
            return

        print("\nLibrary Books:")
        for book in self.books:
            print(f"Title: {book.title}")
            print(f"Author: {book.author}")
            print(f"Year: {book.year}")
            print("--------------------")

    # def searching for a book by title
    def searching_book (self, title):
        for book in self.books:
            if book.title == title:
                print(f'this is your book:')
                print(f"Title: {book.title}")
                print(f"Author: {book.author}")
                print(f"Year: {book.year}")
                print("--------------------")
                return
        print('does not found')
    # def removing book
    def removing_book (self, title):
        for book in self.books:
            if book.title == title:
                self.books.remove(book)
                print('DELETED!!')
                for book in self.books:
                    print(f"Title: {book.title}")
                    print(f"Author: {book.author}")
                    print(f"Year: {book.year}")
                    print("--------------------")
                return
        print("there not book")
    # count book
    def count_book (self):
        count = len(self.books)
        print(f'BOOK NUMBERS: {count}')
    # def cheking book available
    def available_book (self, title):
        for book in self.books:
            if book.title == title:
                print("book is available")
                return
            print('book is not available')
            
            