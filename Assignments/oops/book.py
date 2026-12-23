#Book Library
#Create a class Book with fields: title, author, and price.
#Use setters to assign values and a method to print book details.

class Book:
    def __init__(self, title="", author="", price=0):
        self.__title = title
        self.__author = author
        self.__price = price

    def set_title(self, title):
        self.__title = title

    def set_author(self, author):
        self.__author = author

    def set_price(self, price):
        self.__price = price

    def display(self):
        print("-" * 50)
        print(f"Book's Title: {self.__title}")
        print(f"Book's Author: {self.__author}")
        print(f"Book's Price: {self.__price}")


obj = Book("Harry Potter", "J.K. Rowling", 2500)
obj.display()

obj.set_author("JK Rowling")
obj.set_price(3500)
obj.display()