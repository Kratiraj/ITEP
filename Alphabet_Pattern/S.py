n=int(input("Enter Value : "))

for i in range(1,n+1):
    for j in range(1,n-1):
        if (i==1 or i==4 or i==7)or (j==1 and i<5) or (j==5 and i>4):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()