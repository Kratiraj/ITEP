# Q36) WAP to reverse a number.
n=int(input("Enter number: "))
original=n
if n<0:
    n=-n
reverse=0
while n>0:
    digit=n%10
    reverse=reverse*10+digit
    n=n//10
if original<0:
    reverse=-reverse
print("Reverse =",reverse)
