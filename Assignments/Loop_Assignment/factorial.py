# WAP to find out the factorial of a number.
n = int(input("Number is : "))

fact = 1

for i in range(n,0,-1):
    fact = fact*i
print(fact)