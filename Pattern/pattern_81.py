#     *
#    ***
#   ***** 
#  ******* 
#   ***** 
#    *** 
#     *


n=4
for i in range(1,n+1):
    for j in range(1,n-i+1):
        print(" ",end=" ")

    for k in range(1,2*i):
        print("*",end=" ")
    print()
temp=1
for i in range(3,0,-1):
    
    for j in range(temp):
        print(" ",end=" ")
    for k in range(1,2*i):
        print("*",end=" ")
    temp+=1
    print()