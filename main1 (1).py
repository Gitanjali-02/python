import threading
import time
from datetime import date, timedelta

import fine                                   # Q8: our own module


# ===== Q1, Q3, Q4, Q7, Q9: Book class ========================================
class Book:
    def __init__(self, book_id, title, author, copies=1):      # Q1: constructor
        self.book_id = book_id
        self.title = title
        self.author = author
        self.__copies = 0                                       # Q3: private
        self.set_copies(copies)
        self.issue_date = None                                  # Q7

    # Q3: getter and setter
    def get_copies(self):
        return self.__copies

    def set_copies(self, copies):
        if copies < 0:
            raise ValueError("Copies cannot be negative")
        self.__copies = copies

    # Q4: core logic
    def issue_book(self, issue_date):
        if self.__copies == 0:
            raise Exception("No copies available")
        self.__copies -= 1
        self.issue_date = issue_date                            # Q7
        return True

    def return_book(self):
        self.__copies += 1

    # Q7: datetime
    def due_date(self):
        return self.issue_date + timedelta(days=14)

    def days_late(self, return_date):
        return (return_date - self.due_date()).days

    def display(self):                                          # Q2
        print(f"{self.book_id:<4}{self.title:<22}{self.author:<18}copies={self.__copies}")


# Q2: create objects and display
b1 = Book(1, "Python Basics", "Guido Rossum", 2)
b2 = Book(2, "Data Structures", "Mark Allen", 1)
print("--- Q2 ---")
b1.display()
b2.display()

# Q3: validation
print("--- Q3 ---")
b1.set_copies(5)
print("copies now:", b1.get_copies())
try:
    b1.set_copies(-2)
except ValueError as e:
    print("Error:", e)

# Q4: issue / return
print("--- Q4 ---")
b2.issue_book(date(2026, 11, 1))
print("Issued. Copies left:", b2.get_copies())
b2.return_book()
print("Returned. Copies now:", b2.get_copies())


# ===== Q5, Q9: Library (container class) ======================================
class Library:
    def __init__(self, name):
        self.name = name
        self.__books = []

    def add_book(self, book):
        self.__books.append(book)

    def search_by_title(self, text):
        return [b for b in self.__books if text.lower() in b.title.lower()]

    def find(self, book_id):
        for b in self.__books:
            if b.book_id == book_id:
                return b
        return None

    def total_copies(self):
        return sum(b.get_copies() for b in self.__books)

    def display_all(self):
        print("Library:", self.name)
        for b in self.__books:
            b.display()                                         # delegation

    # Q9: operator overloading
    def __add__(self, other):
        merged = Library(self.name + " + " + other.name)
        for b in self.__books + other.__books:
            merged.add_book(b)
        return merged

    def __len__(self):
        return len(self.__books)

    def __str__(self):
        return f"Library({self.name}, {len(self)} titles)"


print("--- Q5 ---")
lib = Library("Central")
lib.add_book(b1)
lib.add_book(b2)
lib.display_all()
print("Search 'data':", [b.title for b in lib.search_by_title("data")])
print("Total copies:", lib.total_copies())


# ===== Q6: exception handling =================================================
def issue(library, book_id, issue_date):
    try:
        book = library.find(book_id)
        if book is None:
            raise ValueError("Book not found")
        book.issue_book(issue_date)
    except ValueError as e:
        print("Error:", e)
    except Exception as e:
        print("Error:", e)
    else:
        print(f"'{book.title}' issued, due on {book.due_date()}")
    finally:
        print("Transaction complete")


print("--- Q6 ---")
issue(lib, 1, date(2026, 11, 1))      # works
issue(lib, 99, date(2026, 11, 1))     # not found
single = Library("Annex")
single.add_book(Book(7, "Rare Book", "Anon", 1))
issue(single, 7, date(2026, 11, 1))   # works, last copy
issue(single, 7, date(2026, 11, 2))   # no copies

# ===== Q7: datetime ===========================================================
print("--- Q7 ---")
bk = Book(3, "Networks", "A. Tanenbaum", 1)
bk.issue_book(date(2026, 11, 1))
print("Issued on :", bk.issue_date)
print("Due date  :", bk.due_date())
returned = date(2026, 11, 25)
late = bk.days_late(returned)
print("Days late :", late)

# ===== Q8: module =============================================================
print("--- Q8 ---")
print("Fine for", late, "days late = Rs", fine.calculate_fine(late))
print("Fine for 5 days late  = Rs", fine.calculate_fine(5))
print("Fine for 0 days late  = Rs", fine.calculate_fine(0))

# ===== Q9: operator overloading ===============================================
print("--- Q9 ---")
other = Library("Branch")
other.add_book(Book(10, "Operating Systems", "Galvin", 3))
combined = lib + other
print(combined, "|", len(combined), "titles")
combined.display_all()


# ===== Q10: multithreading ====================================================
def send_reminders():
    print("Sending reminder emails...")
    time.sleep(1)
    print("Reminders sent.")


def update_fines():
    print("Updating fine records...")
    time.sleep(2)
    print("Fine records updated.")


def generate_report():
    print("Generating monthly report...")
    time.sleep(1.5)
    print("Report generated.")


print("--- Q10 ---")
start = time.perf_counter()
t1 = threading.Thread(target=send_reminders)
t2 = threading.Thread(target=update_fines)
t3 = threading.Thread(target=generate_report)
t1.start(); t2.start(); t3.start()
t1.join(); t2.join(); t3.join()
print(f"All library tasks finished in about {time.perf_counter() - start:.0f} seconds")
