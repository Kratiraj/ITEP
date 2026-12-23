"""18. Write a Java program to create a class called "Restaurant"
 with attributes for menu items, prices, and ratings, and methods 
 to add and remove items, and to calculate average rating.
"""

class Reastruant:

    sum=0
    ct=0
    def __init__(self):
        self.__menuitems=[]
        self.__prices=[]
        self.rating=[]
        

    def addItem(self,menuitems,prices):
       if menuitems not in self.__menuitems:
        self.__menuitems.append(menuitems)
        self.__prices.append(prices)
       else:
          print("Item already exist..")

    def removeItem(self,menuitem):
        for i in range(len(self.__menuitems)):
          if self.__menuitems[i]==menuitem:
            self.__menuitems.remove(self.__menuitems[i])
            self.__prices.remove(self.__prices[i])
            print(f"{menuitem} remove succesfully")
            break
          
        

    def addRating(self,rate):
       Reastruant.sum=Reastruant.sum+rate
       Reastruant.ct+=1
       if rate>0 and rate<6:
        self.rating.append(rate)
       else:
          print("Invalid Rating..")

    def calculateRating(self):
       ratings=Reastruant.sum/Reastruant.ct
       print(f"Average rating Is:{ratings}")

    def get(self):
       print(f"Menu Items :{self.__menuitems}")
       print(f"Menu Items price:{self.__prices}")
       print(f"Rating :{self.rating}")


r1=Reastruant()
r1.addItem("Dal",200)
r1.addItem("Roti",17)
#r1.addItem("Dal",210)
r1.addItem("paneer",345)
r1.addItem("makhni",456)
#r1.removeItem("Dal")
r1.addRating(4)



r2=Reastruant()
r3=Reastruant()
r4=Reastruant()

r2.addRating(4)
r3.addRating(5)
r4.addRating(2)
r4.calculateRating()



