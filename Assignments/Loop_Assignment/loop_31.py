# Q31) 9 99 999 9999 99999 ...
n=int(input("Enter number of terms: "))
value=0
for i in range(n):
    value=value*10+9
    print(value,end=" ")
print()
