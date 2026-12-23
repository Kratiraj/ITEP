a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

for n in range(a, b + 1):
    print("\nFactors of", n, "are:")

    for i in range(1, n + 1):
        if n % i == 0:
            print(i, end=" ")