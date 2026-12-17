from book import Book
from library import Library
from database import Database



book1 = Book("man",'hmm', 1925, 1)
book2 = Book("san", "Harper Lee", 1960, 2)
#  adding books to the library
library = Library()
library.add_book(book1)
library.add_book(book2)


# library.searching_book('To Kill a Mockingbird')

# library.removing_book('san')
# library.show_books()

# library.count_book()
# library.available_book('kim')


db = Database()
db.create_table()

# db.books()

db.showing_books()
db.search_book()

db.add_book()
db.update_book()
db.deleting_books()

db.close()