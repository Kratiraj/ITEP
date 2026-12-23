# Write a Java program to input marks of five subjects Physics, Chemistry, Biology, Mathematics and Computer.          Calculate percentage and grade according to following: 
#	Percentage >= 90% : Grade A 
#	Percentage >= 80% : Grade B 
#	Percentage >= 70% : Grade C 
#	Percentage >= 60% : Grade D 
#	Percentage >= 40% : Grade E 
#	Percentage < 40% : Grade F

physics = int(input("Enter Physics marks: "))
chemistry = int(input("Enter Chemistry marks: "))
biology = int(input("Enter Biology marks: "))
mathematics = int(input("Enter Mathematics marks: "))
computer = int(input("Enter Computer marks: "))

percentage= ((physics + chemistry + biology + mathematics + computer)*100)/500


print(f"Percentage:{percentage}%")

if percentage >= 90:
    print("Grade A")
elif percentage >= 80:
    print("Grade B")
elif percentage >= 70:
    print("Grade C")
elif percentage >= 60:
    print("Grade D")
elif percentage >= 40:
    print("Grade E")
else:
    print("Grade F")