# right diagonal
x=[[1,2,3],[4,5,6],[7,8,9]]

for i in range (len(x)):
    for j in range (len(x[i])):
        if i+j==len(x)-1:
            print(x[i][j],end=" ")
        else:
            print(" ",end=" ")
    print()