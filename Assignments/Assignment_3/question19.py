# Write a program to input choice from user. If user enter ‘+’ as choice then calculate addition of 2 number. If #Choice ‘>’ then check which number is greaterst. If choice is ‘==’ then check both number is equal or not.


choice = input("Enter choice (+, >, ==): ")

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

if choice == '+':
    print("Addition:", num1 + num2)

elif choice == '>':
    if num1 > num2:
        print(f"Greatest number:{num1}")

    else:
        print(f"Greatest number:{num2}")

elif choice == '==':
    if num1 == num2:
        print("Both numbers are equal")
    else:
        print("Both numbers are not equal")

else:
    print("Invalid choice")