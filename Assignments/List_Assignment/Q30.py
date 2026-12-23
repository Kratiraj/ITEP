#Suppose A, B, C are arrays of integers of size M, N, and M + N respectively. The numbers in array A appear in ascending order while the numbers in array B appear in descending order. Write a java progtam to produce third array C by merging arrays A and B in ascending order.

A=[1,2,4,5,9,10,14,48]
B=[9,8,7,6,5,4,3,2,1]


arr3=A+B

for i in range(len(arr3)-1):               
    for j in range(i+1,len(arr3)):         
        if arr3[i]>arr3[j]:                
            arr3[i],arr3[j]=arr3[j],arr3[i]
print(arr3)






for i in range(len(arr3)-1):
    for j in range(i+1,len(arr3)-1):
        if arr3[i] == arr3[j]:
            arr3.pop(j)
    

print(arr3)
    









