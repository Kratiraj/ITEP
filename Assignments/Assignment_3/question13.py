#Write a  program that keeps a number from the user and generates an integer between 1 and 7 and displays the name of the weekday.
#Test Data
#Input number: 3
#Expected Output :
#Wednesday

num = int(input("Enter a number : "))

if num == 1:
    print("Monday")
elif num == 2:
    print("Tuesday")
elif num == 3:
    print("Wednesday")
elif num == 4:
    print("Thursday")
elif num == 5:
    print("Friday")
elif num == 6:
    print("Saturday")
elif num == 7:
    print("Sunday")
else:
    print("Error")