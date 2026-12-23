n=int(input("Enter the :"))
for i in range(n):
    for j in range(i+1,0,-1):
        print(j,end=" ")
    print()
x=1
for i in range(1,n+1):
    for j in range(1,i+1):
        print(x,end="")
        x+=1
    print()
# for i in range(n):
#     for j in range(n-i):
#         print(end=" ")
#     for k in range(i+1):
#         print("*",end=" ")
#     print()


# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print(i,end="")
#     print()

# for i in range(n,0,-1):
#     for j in range(1,i+1):
#         print(j,end="")
#     print()


# for i in range(n,0,-1):
#     for j in range(n,i,-1):
#         print(i,end="")
#     print()



# for i in range(n):
#     for j in range(n,i,-1):
#         print(j,end="")
#     print()