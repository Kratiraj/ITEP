
#      1
#     212
#    32123
#   4321234
#  543212345
# 65432123456
n=int(input("Value is :"))
for i in range(1,n):

    for u in range(1,n-i):
        print(end=" ")
    for j in range(i,1,-1):
        print(j,end="")

    for k in range(1,i+1):
        print(k,end="")
    print()
            