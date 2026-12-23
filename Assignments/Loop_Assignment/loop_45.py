# Q45) WAP to find out the sum of all the digits of a number.
n=int(input("Enter number: "))

total=0
while n>0:
    total=total+n%10
    n=n//10
print("Sum of digits =",total)
