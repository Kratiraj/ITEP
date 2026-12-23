n = int(input("Enter Value: "))

for i in range(n):
    for j in range(n):
        if i == 0 or j == ((n//2)+1) or (i==n-1 and j<n//2+1 and j>0) or (j==1 and i>n//2) :
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()