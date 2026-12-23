n = int(input("Enter the value:"))
#     1
#    12
#   123
#  1234
# 12345

for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end="")

    for j in range(1,i+1):
        print(j,end="")
    print()

print("-"*50)
#     1
#    22
#   333
#  4444
# 55555

for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end="")

    for j in range(1,i+1):
        print(i,end="")
    print()

print("-"*50)
#     A
#    AB
#   ABC
#  ABCD
# ABCDE
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end="")

    for j in range(1,i+1):
        print(chr(64+j),end="")
    print()