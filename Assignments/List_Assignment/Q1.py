# Q.1 Peak an element

# An element is called a peak element if its value is not smaller than the value of its adjacent elements(if they exists).
# Given an array arr[] of size N, find the index of any one of its peak elements.
# Note: The generated output will always be 1 if the index that you return is correct. Otherwise output will be 0.


arr=[1,5,3,7,2,8,4]

# if len(arr)==1:
#     print("1")
# else:
#     for i in range(len(arr)-1):
#         if i==0 and arr[i]>arr[i+1]:
#             print(arr[i])
#         if i==(len(arr)-1) and arr[i]>arr[i-1]:
#             print(arr[i])
#             break
#         if (arr[i]>arr[i+1]) and (arr[i]>arr[i-1]):
#             print(arr[i])
#             break

#     else:
#         print("0")

arr = [1, 5, 3, 7, 2, 8, 4]

if len(arr) == 1:
    print(arr[0])

else:
    for i in range(len(arr)):

        if i == 0:
            if arr[i] > arr[i+1]:
                print(arr[i])

        elif i == len(arr)-1:
            if arr[i] > arr[i-1]:
                print(arr[i])

        else:
            if arr[i] > arr[i+1] and arr[i] > arr[i-1]:
                print(arr[i])

    
# It will print only first peak element

# low =0 
# high = len(arr)-1

# while low<high:
#     mid = (low+high)//2

#     if arr[mid]<arr[mid+1]:
#         low = mid+1

#     else:
#         high = mid


# print(arr[low],low)