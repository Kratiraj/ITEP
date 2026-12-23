# Q25) 1 27 125 343 ...
n=int(input("Enter number of terms: "))
for i in range(1,n+1):
    odd=2*i-1
    print(odd*odd*odd,end=" ")
print()
