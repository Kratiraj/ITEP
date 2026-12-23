# Book Library
# Create a class Book with fields: title, author, and price.
# Use setters to assign values and a method to print book details.

class Book_Library:

    def __init__(self,title,author,price):
        self.__title = title
        self.__author = author
        self.__price = price

    def set_title(self,title):
        self.__title = title


    def set_author(self,author):
        self.__author = author
    
    def set_price(self,price):
        self.__price = price

    def get_title(self):
        return self.__title

    def get_author(self):
        return self.__author
    
    def get_price(self):
        return self.__price
    
    def display(self):
        print("Title : ",self.__title)
        print("Author : ",self.__author)
        print("Price : ",self.__price)
    



lib = Book_Library("The 11 rules of life ","Chetan Bhagat",250)
lib.display()
lib.set_title("A")
lib.set_author("B")
lib.set_price(500)
lib.display()