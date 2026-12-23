# 7 7 7 7 7 7 7 7 
#   6 6 6 6 6 6 6 
#     5 5 5 5 5 5 
#       4 4 4 4 4 
#         3 3 3 3 
#           2 2 2 
#             1 1

n = int(input("Enetr Value : "))
for i in range(n,0,-1):
    for k in range(n-i):
        print(" ",end=" ")

    for j in range(i+1):
        print(i,end=" ")

    print()