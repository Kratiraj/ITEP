binary=int(input("Enter binary number : "))

temp=binary
decimal=0
mul=1
while temp!=0:
    remainder=temp%10
    decimal+=mul*remainder
    temp=temp//10
    mul+=2
print(f"Decimal of {binary} is {decimal}")