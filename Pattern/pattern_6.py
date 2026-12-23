# 1 
# 0 0 
# 1 1 1 
# 0 0 0 0 
# 1 1 1 1 1

n = int(input("Enter Number :"))

for i  in range(1,n+1):
    for j in range(i):
        if i%2==0:
            print("0",end=" ")
        else:
            print("1",end=" ")
    print()