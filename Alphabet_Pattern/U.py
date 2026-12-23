n=int(input("Enter Value : "))
for i in range(n):
    for j in range(n):
        if  j==n-1 or j==0  or i==n-1 and j>0 and j<n-1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()