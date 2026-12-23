# WAP to x ^ y

x= int(input("Value of X "))
y = int(input("Vlaue of Y: "))

pow =1

for i in range(y):
    pow = pow * x

print(f"Power of {x}^{y} is {pow}")