#53) WAP to print all the strong numbers between two entered numbers
n1 = int(input("Enter first number: "))
n2 = int(input("Enter second number: "))

for num in range(n1, n2 + 1):
    temp = num
    sum = 0

    while temp > 0:
        digit = temp % 10

        
        fact = 1
        for i in range(1, digit + 1):
            fact = fact * i

        sum = sum + fact
        temp = temp // 10

    if sum == num:
        print(num, end=" ")