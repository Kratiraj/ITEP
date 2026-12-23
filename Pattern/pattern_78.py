#       1 
#     1 2
#   1 2 3 
# 1 2 3 4
#   1 2 3 
#     1 2
#       1

n=4
for i in range(1,n+1):
    for j in range(n-i,0,-1):
        print(" ",end=" ")

    for k in range(1,i+1):
        print(k,end=" ")
    print()
temp=1
for i in range(3,0,-1):
    for j in range(1,temp+1):
        print(" ",end=" ")
    for k in range(1,i+1):
        print(k,end=" ")
    temp+=1
    print()