from datetime import datetime

class Book:
    def __init__(self,book_id,title,author):#store basic book details
        self.book_id =book_id
        self.title =title
        self.author= author
        self.available =True

    def __str__(self): #show book details
        status = "Available" if self.available else "Checked Out"
        return f"{self.book_id}|{self.title}|{self.author}|{status}"

class Library: 
    def __init__(self):
        self.books =[]
        self.logs =[]

    def add_book(self,book): #add new book
        self.books.append(book)

    def list_book(self): #display books
        for book in self.books:
            print(book)

    def check_out(self,book_id,user):
        for book in self.books: #search book by book_id
            if book.book_id ==book_id:
                if not book.available:
                    print("Book is already checked out")
                    return
                book.available =False 
                self.add_log(book.title,user,"Checked Out") #add log entry
                print("Book checked out successfully")
                return
        print("Book not found")

    def check_in(self,book_id,user):
        for book in self.books:
            if book.book_id == book_id:
                if book.available:
                    print("Book is already available")
                    return
                book.available= True
                self.add_log(book.title,user,"Checked In")
                print("Book checked in successfully")
                return
        print("Book not found")

    def add_log(self,book_title,user,action):#it stores transaction logs
        time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.logs.append(f"{time}|{user}|{action}|{book_title}")

    def show_logs(self): #display transaction logs
        for log in self.logs:
            print(log)

lib = Library()

lib.add_book(Book(1, "Python Basics", "ABC"))
lib.add_book(Book(2, "Data Structures", "DEF"))
lib.add_book(Book(3, "Machine Learning", "XYZ"))

print("\nAll Books:")
lib.list_book()

print("\nChecking out books:")
lib.check_out(1, "Mahek")
lib.check_out(3, "Reeya")

print("\nBooks after checkout:")
lib.list_book()

print("\nChecking in books:")
lib.check_in(1, "Mahek")

print("\nBooks after check-in:")
lib.list_book()

print("\nTransaction Logs:")
lib.show_logs()
