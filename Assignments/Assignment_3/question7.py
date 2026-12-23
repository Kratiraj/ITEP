#A student will not be allowed to sit in exam if his/her attendence is less than 75%.
#Take following input from user
#Number of classes held
#Number of classes attended.
#And print
#percentage of class attended
#Is student is allowed to sit in exam or not.


#Modify the above question to allow student to sit if he/she has medical cause. Ask user if he/she has medical cause or not ( 'Y' or 'N' ) and print accordingly.


classes_held = int(input("Enter number of classes held: "))
classes_attended = int(input("Enter number of classes attended: "))
medical = input("Does have medical cause :")
percentage = (classes_attended / classes_held) * 100

print(f"Attendance percentage: {percentage}%")

if percentage >= 75:
    print(f"Student is allowed to sit in the exam.")
elif medical=="yes":
    print(f"Student is allowed to sit in the exam due to medical cause.")
else:
    print(f"Student is not allowed to sit in the exam.")


