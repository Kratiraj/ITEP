# WAP for Perfect Number

n = int(input("number is : "))

temp = n 

sum = 0

for i in range(1,n//2+1):
    if n%i==0:
        sum = sum+i


if sum == n:
    print("Perfect")
else:
    print("Not Perfect")