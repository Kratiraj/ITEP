#Write a program to accept percantage from the user and
#display grade according to the following criteria
#  Marks	  		Grade
#  > 90       		 A
#  >80 and <=90		 B
#  >=60 and <=80		 C
#  below 60		 D


percentage = float(input("Enter percentage: "))

if percentage > 90:
    print("Grade A")
elif percentage > 80:
    print("Grade B")
elif percentage >= 60:
    print("Grade C")
else:
    print("Grade D")