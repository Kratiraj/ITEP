#             1  
#          1  *  1  
#       1  *  *  *  1  
#    1  *  *  *  *  *  1  
# 1  1  1  1  1  1  1  1  1  

n=5

for i in range (1,n+1):
    for j in range(1,n-i+1):
        print("  ",end=" ")
    for k in range(1,2*i):
        if (k==2 and i==2) or (i==3 and k==2) or (i==3 and k==3)or (i==3 and k==4) or (i==4 and k==2) or (i==4 and k==3)or (i==4 and k==4) or (i==4 and k==5) or (i==4 and k==6):
            print("* ",end=" ")
        else:
            print("1 ",end=" ")
    print()