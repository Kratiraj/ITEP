"""8. Write a Java program to create class called "TrafficLight" 
with attributes for color and duration, 
and methods to change the color and check for red or green."""


class TrafficLight:

    def __init__(self,color,duration):
        self.__color=color
        self.__duration=duration

    def changecolor(self,color):
        self.__color=color

    def check(self):
        if  self.__color=="red" :
            print("Light Is RED")
        elif self.__color=="green":
            print("Light is Green")
        elif self.__color=="yellow":
            print("Light is Yellow")
        else:
            print(f"Lignt is {self.__color}")

    def get(self):
        print(f"color is :{self.__color}\nduration is :{self.__duration} ")

obj=TrafficLight("red",5)
obj.changecolor("yellow")
obj.check()
print(obj.get())

obj1=TrafficLight("red",30)
obj1.get()