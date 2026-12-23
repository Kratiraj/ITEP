
#5. Write a Java program to create a class called "Book" with attributes for title, 
# author, and ISBN, and methods to add and remove books from a collection.



class book:
    books ={}
    def __init__(self,title="",author="",isbn=0):
        self.__title=title
        self.__author=author
        self.__isbn=isbn

       
        

       
    def add_books(self):
      self.books[self]=({
        "title": self.__title,
        "author": self.__author,
        "ISBN": self.__isbn
     })


    def remove1(self):
        if self in book.books:
         del book.books[self]
         print("remove succesfully")
        else:
           print("Not present in dictionary")


    def display(self):
         #if self in book.books:
            #print(book.books[self])
         #else:
            #print("Deleted")
        for i in book.books:
          print(book.books[i])

obj=book("Harry potter","J K Rowling",1)
obj1=book('Billion of Dreams','Sachin tendulkar',2)
obj2=book('MS Dhoni ','Nitesh tiwari',3)
obj.add_books()
obj1.add_books()
obj2.add_books()
obj.display()

obj.remove1()
obj.display()


        