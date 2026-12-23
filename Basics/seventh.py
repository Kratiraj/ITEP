n=int(input("value : "))

# for i in range(n,0,-1):
#     for k in range(n-i):
#         print(" ",end=" ")
#     for j in range(1,i+1):
#        print(chr(64+j),end=" ")

#     print()

# for i in range(n,0,-1):
#     for k in range(n-i):
#         print(" ",end=" ")
#     for j in range(1,i+1):
#        print(j,end=" ")

#     print()

# for i in range(n,0,-1):
#     for k in range(n-i):
#         print(" ",end=" ")

#     for j in range(i+1):
#         print(i,end=" ")

#     print()

# for i in range(n,0,-1):
#     for k  in range(n-i):
#         print(" ",end=" ")

#     for j in range(1,i+1):
#         if

# for i in range(1,n+1):
#     for j in range(i):
#         print("*",end=" ")
#     print("  ",end="")
#     for j in range(i):
#         print("*",end=" ")

#     print()
n = int(input("Enter number of rows: "))

# # Upper part
# for i in range(n, 0, -1):

#     for j in range(1, i + 1):
#         print("*", end="")

#     for j in range(1, 2 * (n - i) + 1):
#         print(" ", end="")

#     for j in range(1, i + 1):
#         print("*", end="")

#     print()

# # Lower part
# for i in range(1, n + 1):

#     for j in range(1, i + 1):
#         print("*", end="")

#     for j in range(1, 2 * (n - i) + 1):
#         print(" ", end="")

#     for j in range(1, i + 1):
#         print("*", end="")

#     print()

n = int(input("Enter number: "))

for i in range(1, n + 1):
    print(i)

for i in range(1, n + 1):
    print(i, end="")

for i in range(n - 1, 0, -1):
    print(i, end="")

print()

for i in range(n, 0, -1):
    print(i)