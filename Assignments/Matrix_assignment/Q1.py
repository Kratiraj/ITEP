x = [[1,2,3],[4,5,6],[7,8,9]]

for i in range(len(x)):
    for j in range(len(x[i])):
        if x[i]<x[j]:
            print("0",end="")

    for j in range(i,len(x[i])):
        print(x[i][j],end="")
    print()
