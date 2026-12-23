# Q41) WAP to find out LCM of a number.
a=int(input("Enter first number: "))
b=int(input("Enter second number: "))
if a<0:
    a=-a
if b<0:
    b=-b
if a==0 or b==0:
    print("LCM = 0")
else:
    lcm=a
    while lcm%b!=0:
        lcm=lcm+a
    print("LCM =",lcm)
