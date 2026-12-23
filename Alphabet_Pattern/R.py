n=int(input("Enter Value : "))
for i in range(n):
    for j in range(n):
        if  (j==n-1 and i<n//2) or j==0  or i==n//2 or i==0 or (i==j and i>n//2):
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()