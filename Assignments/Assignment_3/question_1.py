#1. Take values of length and breadth of a rectangle from user and check if it is square or not.

length = int(input("Length of rectangle : "))
breadth = int(input("Breadth of rectangle :"))

if length==breadth:
    print("It is a Square")
else:
    print("It is Not a square")