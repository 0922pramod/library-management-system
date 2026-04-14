#type: ignore
from datetime import datetime, timedelta
class book:
    def __init__(self, book_id, title, author):
        self.book_id=book_id
        self.title=title
        self.author=author
        self.is_available=True
    
    def borrow(self, borrower_id):
        if self.is_available:       # or     if self.is_available:
            self.is_available=False     #    sel.is_available=True
            self.borrower_id=borrower_id   # return False
            return True                    # else:
        else:                                #  self.borrower_id=borrower_id
            return False                      # return True
    def return_book(self):
        if self.is_available:
            self.is_available=True
            self.borrower_id=None
            return True
        else:
            return False
    def __status__(self):
        if self.is_available:
            status="available"
        else:
            f"borrowed by user{self.borrower_id}"
            return f"book ID: {self.book_id}, title:{self.title}, author:{self.author}" 
        
class borrower():
    def __init__(self, user_id, name):
        self.user_id=user_id
        self.name=name
        self.borrower_id=[]
    def add_book(self, book_id):
        self.borrower_id.append(book_id)
    def remove_book(self, book_id):
        self.borrower_id.remove(book_id)
    def _status__(self):
        return f"user id:{self.user_id}, name:{self.name}, borrowed:{len(self.borrowed_books)}"

        
class librarysystem():                #error pos
    def __init__(self):
        self.books={}
        self.borrowers={}
        self.borrow_records={}
        self.fine_per_day=2  #penalty
    def add_book(self, book):
        self.books[book.book_id]=book
    
    def add_borrower(self, borrower):
        self.borrowers[borrower.user_id]=borrower
    
    def borrow_book(self, book_id, user_id, days_to_borrow=7):
        if book_id in self.books and user_id in self.borrowers:
            book=self.books[book_id]
            borrower=self.borrowers[user_id]
            if book.borrow(user_id):
                borrower.add_book(book_id)
                due_date= datetime.now()+timedelta(days=days_to_borrow)
                self.borrow_records[(book_id, user_id)]=due_date
                return f"book:{book.title}, borrowed by {borrower.name}, due date:{due_date.strftime('%d-%m-%y')}"                                   #error po
            else:
                return "book is not available"
        else:
            return "book or user not found"
    
    def return_book(self, book_id, user_id):
        if book_id in self.books and user_id in self.borrowers:
            book=self.books[book_id]
            borrower=self.borrowers[user_id]
            if not book.is_available and book.borrower_id==user_id:
                book.return_book()
                borrower.remove_book(book_id)
                record_key=(book_id, user_id)
                if record_key in self.borrow_records:
                    due_date=self.borrow_records[record_key]
                    return_date=datetime.now()
                    if return_date > due_date:
                        days_late=(return_date - due_date).days
                        fine= days_late*self.fine_per_day
                        del self.borrow_records[record_key]
                        return f"book returned late by {days_late} days,  fine: {fine}rs"
                    else:
                        del self.borrow_records[record_key]
                        return "book is returned on date"
            
                else:
                    return "book returned"
            
            else:
                return " book was not borrowed by this user"
        
        else:
            return "book or user is not found"
    
    def view_availability(self):
        print("current book available")
        for book in self.books.values():
            print(f" --{book}")

    def view_borrowers(self):
        print(" current borrowers")
        for borrower in self.borrowers.values():
            print(f"--{borrower}")

    def check_penalities(self, user_id):
        if user_id in self.borrowers:
            total_fine=0
            current_date=datetime.now()
            for (book_id, user_id), due_date in self.borrow_records.items():
                if user_id==user_id and current_date > due_date:
                    days_late=(current_date-due_date).days
                    total_fine += days_late*self.fine_per_day
            return f"total penalties for users {user_id}: {total_fine}rs"

        else:
            return " user is not found"
        
library=librarysystem()
book1 =book(100, "the king", "pramod")
book2 = book(101, "the great", "vijay")
library.add_book(book1)
library.add_book(book2)

user1 = borrower(1, "raju")
user2 = borrower(2, "ravi")
library.add_borrower(user1)
library.add_borrower(user2)

library.view_availability()

print(f"{library.borrow_book(100, 1)}")

print(f"{library.borrow_book(101, 2)}")

library.view_availability()
library.view_borrowers()

print(f" {library.check_penalities(1)}")

print(f"{library.return_book(100, 1)}")

library.view_availability()
 