# Q30) 1+11+111+1111+11111.
n=int(input("Enter number of terms: "))
value=0
total=0
for i in range(n):
    value=value*10+1
    total=total+value
print("Sum =",total)
