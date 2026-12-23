"""Movie Rating System
Create a class Movie with fields: name, genre, and rating.
Use setters and create a method isHit() that returns true if rating ≥ 8.0."""

class Movie:

    def set(self,name,genre,rating):
        self.__name=name
        self.__genre=genre
        self.__rating=rating

    def isHit(self):
        if(self.__rating>8.0):
            return True
        else:
            return False

    def show(self):
        print(self.__name,self.__rating,self.__genre)



obj=Movie()
obj.set("Bhoot Bangla","comedy",9.0)
k=obj.isHit()
print(k)
obj.show()



obj1=Movie()
obj.set("rowday rathore","Action",7.0)
k=obj.isHit()
print(k)
obj.show()