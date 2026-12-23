"""
2. Write a Java program to create a class called "Dog" with
 a name and breed attribute. Create two instances of the "Dog" class,
   set their attributes using the constructor
 and modify the attributes using the setter methods and print the updated values."""

class dog:
    name=None
    breed=None
    t=None #static variable
    

    def __init__(self,name,breed):
        self.__name=name
        self.__breed=breed
      

    def set(self, name):
         self.__name=name

    def set2(self,breed):
        self.__breed=breed

    def get(self):
        if dog.t is not self:
            print("-"*50)
        else:
            print("\nupdated value are:-\n")

        dog.t=self
        print(f"Name of dog is:{self.__name}")
        print(f"Breed of dog is :{self.__breed}")
       

obj=dog('max','german sheperd')
obj.get()
obj.set('leo')
obj.get()
obj.set2('labrador')
obj.get()

obj2=dog("reo","siberian husky")
obj2.get()
obj2.set2("husky")
obj2.get()