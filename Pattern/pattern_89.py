#             1  
#          1  0  1  
#       1  0  1  0  1  
#    1  0  1  0  1  0  1  
# 1  0  1  0  1  0  1  0  1  


n=int(input("enter the number : "))

for i in range(1,n+1):
    for j in range(5,i,-1):
        print("  ",end=" ")

    for k  in range((2*i)-1):
        if k%2==0:
            print("1 ",end=" ")
        else:
            print("0 ",end=" ")

    print()