# 1 
# 0 1 
# 1 0 1 
# 0 1 0 1 
# 1 0 1 0 1
n = int(input("Enter Number :"))

for i  in range(1,n+1):
    for j in range(i):
        if (i+j)%2==1:
            print("1",end=" ")
        else:
            print("0",end=" ")
    print()