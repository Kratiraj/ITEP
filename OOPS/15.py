
# 5. Write a Java program to create a class called "Book" with attributes for title, author, and ISBN, and methods to add and remove books from a collection.


class Book:

    def __init__(self, title, author, ISBN):
        self.__title = title
        self.__author = author
        self.__ISBN = ISBN

    def add_book(self, book):
        book.append(self.__title)
        print("Book added successfully!")

    def remove_book(self, book):
        if self.__title in book:
            book.remove(self.__title)
            print("Book removed successfully!")
        else:
            print("Book not found!")

    def display(self):
        print(f"Title: {self.__title}")
        print(f"Author: {self.__author}")
        print(f"ISBN: {self.__ISBN}")


book = ["a", "b", "c", "d"]

cal = Book("Mangal Pandey", "Krishnapal", "708")

cal.add_book(book)

print("After adding:", book)

cal.remove_book(book)

print("After removing:", book)

cal.display()

