n = int(input("Enter the value:"))
for i in range(n,0,-1):
    for k in range(i-1):
        print(" ",end=" ")
    for j in range(1, n - i + 2):
    
            if i == 1:
                print(j, end=" ")
    
            elif j == 1:
                print(1, end=" ")
    
            elif j == n - i + 1:
                print(j, end=" ")
    
            else:
                print(" ", end=" ")
    print()
