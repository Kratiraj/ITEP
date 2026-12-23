"""5. Library Management System
Problem

Design a library system.

Requirements

Each book should contain:

book id
title
author
availability status

____________________________________
Functionalities
Issue book
Return book
Display availability
Count total books using class variable
Additional Challenge

Prevent issuing already issued books.
______________________________________

Concepts Practiced
object state changes
boolean flags
class variables"""

class Library:
    ct=0
    def __init__(self,bookid,title,author,availability):
        self.__bookid=bookid
        self.__title=title
        self.__author=author
        self.__availability=True
        Library.ct+=1

    def Issuebook(self):
        if self.__availability==True:
            self.__availability=False
            print("Book Issue...")
        else:
            print("Book Is Not available or issue to other one...")

    def returnbook(self):
        if self.__availability==False:
            self.__availability=True
            print("Book is return")
        else:
            print("Book is not Issue ..")


    def displayAvailbility(self):
        print(f"_"*50)
        print(f"Title : {self.__title}")
        print(f"Author : {self.__author}")
        print(f"Book Availbility : {self.__availability}")
        

    def objcreate(self):
        print(f"Number of Object is created : {Library.ct}")

l1=Library(110,"Harry potter","J K Rowling","available")
l1.Issuebook()
l1.displayAvailbility()
l1.returnbook()
l1.displayAvailbility()

l2=Library(120,"Billion of dream","Sachin","available")
l2.objcreate()



    


