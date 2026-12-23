"""17. Write a Java program to create a class called "Movie" with attributes for
 title, director, actors, and reviews, and methods for adding and retrieving reviews."""

class Movie:

    def __init__(self,title,director,actors):

        self.__title=title
        self.__director=director
        self.__actors=actors
        self.__reviews=[]


    def reviewadd(self,rev):
        self.__reviews.append(rev)
        print("Review Add Successfully...")

    def reviewremove(self,rev):
        if rev in self.__reviews:
            self.__reviews.remove(rev)
            print("Review Remove Successfully...")
        else:
            print("Not in Reviwes...")

    def get(self):
        print(self.__reviews)

m1=Movie("Alone","Aline singh","Aline Mishra")
m1.reviewadd("Movie is very good..")
m1.reviewadd("Movie is  good as expected..")
m1.reviewadd("Best of all...")
m1.reviewremove("Best of all..")
m1.get()
        