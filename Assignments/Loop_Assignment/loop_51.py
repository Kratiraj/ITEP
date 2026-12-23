#51) WAP to reverse all the numbers between two entered numbers
start = int(input("Enter first number: "))
end = int(input("Enter second number: "))

for num in range(start, end + 1):
    temp = num
    rev = 0

    while temp > 0:
        digit = temp % 10
        rev = rev * 10 + digit
        temp = temp // 10

    print(num, "=", rev)