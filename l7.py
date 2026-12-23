x = [[1,2,3] ,[4,5,6],[7,8,9]]

for i in range(len(x)):
    for c in range(len(x[i])):
        print(x[i][c],end=" ")
    print()

print("*"*50)

for i in x:
    for j in i:
        print(j,end=" ")
    print()