#     A 
#    A B 
#   A B C 
#  A B C D 
# A B C D E 

n=5
alpha=65
for i in range(1,n+1):
    alpha=65
    for j in range(n-i):
        print(" ",end="")

    for k in range(i):
        print(chr(alpha),end=" ")
        alpha+=1
    print()