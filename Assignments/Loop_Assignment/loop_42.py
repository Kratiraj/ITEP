# Q42) WAP to find out HCF of a number.
a=int(input("Enter first number: "))
b=int(input("Enter second number: "))
if a<0:
    a=-a
if b<0:
    b=-b
while b!=0:
    remainder=a%b
    a=b
    b=remainder
print("HCF =",a)
