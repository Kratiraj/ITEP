# 9. Library Management

# Parent:

# LibraryItem

# Derived:

# Book
# Magazine
# Newspaper

# Implement borrowing system.

from abc import ABC , abstractmethod

class LibraryItem(ABC):
    @abstractmethod
    def borrowing(self):
        pass

class Book(LibraryItem):
    def borrowing(self):
        print("Book Borrowed......")

class Magazine(LibraryItem):
    def borrowing(self):
        print("Magazine Borrowed.......")

class Newspaper(LibraryItem):
    def borrowing(self):
        print("NewsPaper Borrowed........")
print("--"*50)
book=Book()
book.borrowing()
print("--"*50)
magzine = Magazine()
magzine.borrowing()
print("--"*50)
newspaper= Newspaper()
newspaper.borrowing()