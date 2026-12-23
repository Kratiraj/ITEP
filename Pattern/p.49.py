#         1 
#       1 0 
#     1 0 1 
#   1 0 1 0 
# 1 0 1 0 1

#n=int(input("Enter N : "))
n=5
for i in range(1,n+1):
    for j in range(1,(n+1)-i):
        print(" ",end=" ")

    for k in range(1,i+1):
        if k%2==0:
            print("0",end=" ")
        else:
            print("1",end=" ")

    print()