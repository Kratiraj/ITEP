#         A
#       A B C
#     A B C D E
#   A B C D E F G
# A B C D E F G H I 

n=5
alpha=65
for i in range(1,n+1):
    alpha=65
    for j in range(n-i):
        print(" ",end=" ")

    for k in range((2*i)-1):
        print(chr(alpha),end=" ")
        alpha+=1
    print()