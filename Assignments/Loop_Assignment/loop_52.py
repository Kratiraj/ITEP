#52) WAP to find out all the Armstrong numbers between two entered numbers
n1 = int(input("Enter first number: "))
n2 = int(input("Enter second number: "))

for num in range(n1, n2 + 1):
    temp = num
    count = 0
    sum = 0

    # Count digits
    while temp > 0:
        count = count + 1
        temp = temp // 10

    temp = num

    # Calculate Armstrong sum
    while temp > 0:
        digit = temp % 10
        sum = sum + digit ** count
        temp = temp // 10

    if sum == num:
        print(num, end=" ")