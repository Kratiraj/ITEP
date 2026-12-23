# Write a program to reverse the array
arr=[3,4,6,78,9]
left = 0
right = len(arr)-1


while left<=right:
    arr[left],arr[right]=arr[right],arr[left]
    left+=1
    right-=1

# for i in range(len(arr)-1):
#     for j in range(i,len(arr)):
#         arr[i],arr[j]=arr[j],arr[i]


print(arr)