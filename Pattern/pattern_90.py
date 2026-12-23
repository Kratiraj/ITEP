#         1         
#         2         
#         3         
#         4         
# 1 2 3 4 5 4 3 2 1 
#         6         
#         7         
#         8         
#         9       

n=10
for i in range (1,10):
    for j in range(1,10):
        if i==5 and j<=5:
            print(j,end=" ")
        elif j==5:
            print(i,end=" ")
        elif i==5 and j>5:
            print(10-j,end=" ")
        elif j==5 and i>5:
            print(10-i,end=" ")
        else:
            print(" ",end=" ")
    print()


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