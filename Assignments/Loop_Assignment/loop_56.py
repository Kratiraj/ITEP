#56) WAP to print factorial of all the numbers between two entered numbers
n1 = int(input("Enter first number: "))
n2 = int(input("Enter second number: "))

for num in range(n1, n2 + 1):
    fact = 1

    for i in range(1, num + 1):
        fact = fact * i

    print(num, "=", fact)