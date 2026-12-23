#         5 
#       4 4 
#     3 3 3 
#   2 2 2 2 
# 1 1 1 1 1 

#n=int(input("Enter N : "))
n=5
temp=5
for i in range(1,n+1):
    for j in range(1,(n+1)-i):
        print(" ",end=" ")

    for k in range(1,i+1):
        print(temp,end=" ")
    print()
    temp-=1