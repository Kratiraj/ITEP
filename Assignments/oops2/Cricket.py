"""15. Cricket Team Management
Problem

Create player management system.

Requirements

Each player:

name
role
runs scored
_____________
Functionalities
Update runs
Display statistics
Maintain total players
Additional Challenge
Find highest scorer among all players."""

class Cricket:
    scored=[]
    ct=0
    def __init__(self,name,role,runscored):

        self.__name=name
        self.__role=role
        self.__runscore=runscored
        Cricket.scored.append(self)
        Cricket.ct+=1

    def updaterun(self,runs):
        for i in Cricket.scored:
         if self == i:
            self.__runscore=runs
            print("Runs update...")
            break
        else:
           print("Runs are not update...")

    def displaystatistic(self):
       print(f"Name : {self.__name}")
       print(f"Role : {self.__role}")
       print(f"Runs : {self.__runscore}")

    @classmethod
    def highestrun(cls):
     temp=0
     for i in cls.scored:
        if temp<i.__runscore:
           temp=i.__runscore
     print("Highest Individual score : ",temp)

    def display(self):
       for i in Cricket.scored:
          print(i.__runscore)

    def numberOfplayer():
        print("No of player:",Cricket.ct)


c1=Cricket("gourav","All-Rounder",123)
c1.display()
c1.updaterun(120)
c1.display()
c1.displaystatistic()
print("_"*50)

c2=Cricket("Rohit","Batsman",1000)
c2.updaterun(45)
c2.displaystatistic()
print("_"*50)
c3=Cricket("Virat","Batsman",140)
c3.displaystatistic()
print("_"*50)

Cricket.highestrun()
Cricket.numberOfplayer()