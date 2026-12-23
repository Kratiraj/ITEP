n = int(input("Enter the value : "))
# 1 2 3 4 5 
# 4 3 2 1 
# 1 2 3 
# 2 1 
# 1 
for i in range(n, 0, -1):

    if i % 2 == 0:
        for j in range(i, 0, -1):
            print(j, end=" ")
    else:
        for j in range(1,i+1):
            print(j, end=" ")

    print()


# 1 2 3 4 5 
# 1 2 3 4 
# 1 2 3 
# 1 2 
# 1 
for k in range(n,0,-1):
    for x in range(1,k+1):
        print(x,end=" ")
    print()


# 5 4 3 2 1 
# 4 3 2 1 
# 3 2 1 
# 2 1 
# 1 

for k in range(n,0,-1):
    for x in range(k,0,-1):
        print(x,end=" ")
    print()
