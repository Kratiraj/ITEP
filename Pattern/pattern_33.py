n= int(input("ENter the number :"))
#         1 
#       2 2 
#     3 3 3 
#   4 4 4 4 
# 5 5 5 5 5 

for i in range(1,n+1):
    for k in range(n-i):
        print(" ",end=" ")
    for j in range(1,i+1):
        print(i,end=" ")
    print()

print("--"*50)
# 1 2 3 4 5 
#   1 2 3 4 
#     1 2 3 
#       1 2 
#         1 

for i in range(n,0,-1):
    for k in range(n-i):
        print(" ",end=" ")
    for j in range(1,i+1):
        print(j,end=" ")
    print()

print("--"*50)
# 5 5 5 5 5 
#   4 4 4 4 
#     3 3 3 
#       2 2 
#         1 
for i in range(n,0,-1):
    for k in range(n-i):
        print(" ",end=" ")
    for j in range(1,i+1):
        print(i,end=" ")
    print()

print("-"*50)

# A B C D E 
#   A B C D 
#     A B C 
#       A B 
#         A 
for i in range(n,0,-1):
    for k in range(n-i):
        print(" ",end=" ")
    for j in range(1,i+1):
        print(chr(64+j),end=" ")
    print()

