# Write a program to cyclically rotate array by one.

arr = [1,2,3,4]

# temp = arr[len(arr)-1]
# print(temp)


count=0
for i in range(0 ,len(arr)):
    index=(i+len(arr)-1)%len(arr)
    print(arr[index],end=" ")

    

# arr[0]=temp
# print(arr)


# for i in range(len(arr)):
#     for j in range(len(arr)):
#         if i==len(arr)-1:
#             index = (i+j)%len(arr)
#             # arr[i] = arr[i - 1]
#             print(arr[index],end=" ")
#     print()