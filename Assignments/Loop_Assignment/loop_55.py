#55) WAP to print all the odd numbers between two entered numbers
n1 = int(input("Enter first number: "))
n2 = int(input("Enter second number: "))

for i in range(n1, n2 + 1):
    if i % 2 != 0:
        print(i, end=" ")