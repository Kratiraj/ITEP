
#  ABCDE
#   ABCD
#    ABC
#     AB
#      A
n=int(input("Vlue : "))


for i in range(n,0,-1):
    for j in range(n-i):
        print(" ",end=" ")
    for k in range(1,i+1):
        print(chr(64+k),end=" ")

    print()