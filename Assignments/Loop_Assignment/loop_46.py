# Q46) WAP to find out the sum of first and last digit of a user entered number.
n=int(input("Enter number: "))

last=n%10
temp=n
while temp>10:
    temp=temp//10
first=temp
print("Sum of first and last digit =",first+last)
