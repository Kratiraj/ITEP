# Write a Java program to create class called "TrafficLight" with attributes for color and duration, and methods to change the color and check for red or green.

import time


class TrafficLight:
    def __init__(self,color, duration):
        self.__color = color
        self.__duration = duration
    def change_color(self,color):
        self.__color = color

    def light(self):
        if self.__color == "red":
            

            print(f"{self.__color} light  please STOP")
        

        elif self.__color == "green":
            print(f"{self.__color} light  please GO")

        for i in range(self.__duration, 0, -1):
                print(i,end=" ")
                time.sleep(1)

cal = TrafficLight("red",5)

cal.light()
print()
cal.change_color("green")
print()
cal.light()



    