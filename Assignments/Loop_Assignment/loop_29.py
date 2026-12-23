# Q29) 1 11 111 1111 11111 ...
n=int(input("Enter number of terms: "))
value=0
for i in range(n):
    value=value*10+1
    print(value,end=" ")
print()
