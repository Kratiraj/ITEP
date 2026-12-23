#         1 
#       1 1 
#     1 * 1 
#   1 * * 1 
# 1 1 1 1 1

n=5
for i in range(1,n+1):
    for j in range(1,n-i+1):
        print(" ",end=" ")
    for k in range(1,i+1):

        if (i==3 and k==2) or (i==4 and k==2)or(i==4 and  k==3):
            print("*",end=" ")
        else:
            print("1",end=" ")
    print()
    