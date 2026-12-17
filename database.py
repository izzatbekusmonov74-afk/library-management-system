import sqlite3

class Database:
    def __init__(self):
        self.connect = sqlite3.connect('librar.db')
        self.coursor = sqlite3.connect.cursor()



import sqlite3

class Database:
    def __init__(self):
        self.connect = sqlite3.connect('librar.db')
        self.cursor = self.connect.cursor()

    def create_table(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY,
                title TEXT,
                author TEXT,
                years INTEGER
            )
        """)
    def books(self):
        self.cursor.execute("""
            INSERT INTO books (title, author, years)
            VALUES
                ('someone', 'someone', 2020),
                ('somebody', 'somebody', 2019),
                ('anybody', 'anybody', 2012)
        """)
        self.connect.commit()
        # ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~``
        # searching book
    def search_book(self):
        searching = input('Would you like search>>>> (yes/no): ')
        
        if searching.lower() == 'yes':
            title = input("Enter title: ")
            
            self.cursor.execute("""
                SELECT * FROM books
                WHERE title = ?
            """, (title,))

        book = self.cursor.fetchone()

        if book:
            print(book)
        else:
            print("Book not found!")    
            
#  ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#  ADD BOOK
    def add_book(self):
        answer = input("Would you like to add a new book? (yes/no): ")

        if answer.lower() == "yes":
            title = input("Enter book title: ")
            author = input("Enter author: ")
            years = input("Enter year: ")

            if not years.isdigit():
                print("Please enter a valid year!")
                return

            years = int(years)

            self.cursor.execute("""
                INSERT INTO books (title, author, years)
                VALUES (?, ?, ?)
            """, (title, author, years))

            self.connect.commit()
            print("Book added successfully!")
            
        
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# update
    def update_book(self):
        answer = input('Would you like to update new book (yes/no): ')
        if answer.lower() == 'yes':
            book_id = int(input('book ID: '))
            title = input("Enter book title: ")
            author = input("Enter author: ")
            years = int(input("Enter year: "))

            self.cursor.execute("""
                UPDATE books 
                SET title = ?, author = ?, years = ?
                WHERE id = ?
                
            """, (title, author, years, book_id))

            self.connect.commit()
            print("Book updated successfully!")

# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#  DELETING BOOKS
    def deleting_books(self):
        answer = input('would you like delete any book (yes/no):  ')
        
        if answer.lower() == 'yes':
            yes_ans = input('book ID THAT YOU WOULD LIKE DELETE :  ')
            self.cursor.execute(""" 
                DELETE FROM books 
                WHERE id = ?
            """, (yes_ans,))

        self.connect.commit()
        print("Book book deleted!")
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#  SHOW THE BOOKS
    def showing_books(self):
        self.cursor.execute("SELECT * FROM books")
        books = self.cursor.fetchall()

        for book in books:
            print(book)

    def close(self):
        self.connect.close()