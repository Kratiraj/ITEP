# Sub array with given sum
# Given an unsorted array A of size N that contains only non-negative integers, find a continuous sub-array which adds to a given number Sz.


arr = [1,2,3,7,5]


target = 17
current_sum = 0
left = 0
right = 0

while left<=right:
    current_sum = current_sum + arr[right]

    while current_sum > target and left < right:
        current_sum = current_sum - arr[left]
        left += 1


    if current_sum == target:
        print(f"{left+1},{right+1}")
        break

    right +=1