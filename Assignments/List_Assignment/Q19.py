# Find largest sum contigeous sub array
# Given an array Arr[] of N integers. Find the contiguous sub-array(containing at least one number) which has the maximum sum and return its sum.

arr=[-1,-2,-3,-4]


max=arr[0]

for i in range(len(arr)):
    sum=0
    for j in range(i,len(arr)):
        sum+=arr[j]
        if sum>max:
            max=sum


print(max)