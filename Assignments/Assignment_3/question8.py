#Write a program to check whether a entered character is lowercase ( a to z ) or uppercase ( A to Z ).


char = input("Enter a character: ")

if char>= 'a' and char <= 'z':
    print("Lowercase ")
elif char>= 'A' and char <= 'Z':
    print("Uppercase ")
else:
    print("It is not an alphabet")

