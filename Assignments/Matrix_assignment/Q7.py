x = [[1,2,3,4],
     [5,6,8,9],
     [2,6,7,8]]

for row in x:
    print(row[::-1])
    

# Transpose matrix

x = [[1,2,3],[4,5,6],[7,8,9]]

for i in range(len(x)):
    for j in range(len(x[i])):
        print(x[j][i], end=" ")
    print()

