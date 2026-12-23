#  Find the kth largest and kth smallest element in array

arr = [5,8,48,99,1,3,57,0,2]
l=2
for i in range(len(arr)-1):
    for j in range(i+1,len(arr)):
        if arr[i]>arr[j]:
            arr[i],arr[j] = arr[j],arr[i]


print(f"Sorted Array Is : {arr}")
print(f"Kth Smallest is : {arr[l-1]}\nKth Largest is : {arr[len(arr)-l]}")