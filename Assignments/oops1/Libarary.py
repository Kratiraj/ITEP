"""11. Write a Java program to create a class called "Library" with a collection 
of books and methods to add and remove books."""

class Libarary:

    def __init__(self):
      self.__book=[]

    def add(self,book):
       self.__book.append(book)

    def remove(self,book):

       if book in self.__book:
          print(f"{book} is successfully remove..")
          self.__book.remove(book)
       else:
          print("{book} is not present in collection..")

    def displayCls(self):
       print(self.__book)


s1=Libarary()
s1.add("maths")
s1.add("rich dad poor dad")
s1.add("quatam mechanic")
s1.add("maths")
s1.remove("maths")
s1.displayCls()