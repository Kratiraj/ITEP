#Suppose X. Y, Z are arrays of integers of size M, N, and M + N respectively. The numbers in array X and Y appear in descending order. Write a java program to produce third array Z by merging arrays X and Y in descending order.

# X=[6,5,4,3,2,1]
# Y=[8,7,6,5,4,2]
arr1 = [7,3,9,2,5]
arr2=[6,1,5,8,4]

# for i in range(len(arr1)-1):
    # for j in range(i+1,len(arr1)):
        # if arr1[i]>arr1[j]:
            # arr1[i],arr1[j]=arr1[j],arr1[i]
# 
# print(arr1)
# 
# 
# for i in range(len(arr2)-1):
    # for j in range(i+1,len(arr2)):
        # if arr2[i]>arr2[j]:
            # arr2[i],arr2[j]=arr2[j],arr2[i]
# 
# print(arr2)

arr3 = arr1+arr2
print(arr3)

for i in range(len(arr3)-1):
    for j in range(i+1,len(arr3)):
        if arr3[i]<arr3[j]:
            arr3[i],arr3[j]=arr3[j],arr3[i]

print(arr3)
print(arr3[::-1])
# i=0
# j=0

# while(i<len(X) and j<len(Y)):
#     if X[i]>Y[j]:
#         Z.append(X[i])
#         i+=1
#     else:
#         Z.append(Y[j])
#         j+=1

# while(i<len(X)):
#     Z.append(X[i])
#     i+=1

# while(j<len(Y)):
#     Z.append(Y[j])
#     j+=1

# print(Z)
    
