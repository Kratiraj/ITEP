# Q23) 1 9 25 49 81 ...
n=int(input("Enter number of terms: "))
for i in range(1,n+1):
    odd=2*i-1
    print(odd*odd,end=" ")
print()
