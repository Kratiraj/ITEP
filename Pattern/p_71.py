# 1 2 3 4 5 6 7 8 9 
#   1 2 3 4 5 6 7 
#     1 2 3 4 5 
#       1 2 3 
#         1 

n=5

for i in range(n,0,-1):
    for j in range(n-i):
        print(" ",end=" ")

    for k in range(1,2*i):
        print(k,end=" ")
    print()