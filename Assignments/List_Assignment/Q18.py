
# Q.17 Find it there is any subarray with sum equals to zero
# Given an array of positive and negative numbers. Find if there is a subarray (of size at-least one) with 0 sum.
# Example 1:
# Input:
# 5
# 4 2 -3 1 6

# Output: 
# Yes
  
# Explanation: 
# 2, -3, 1 is the subarray 
# with sum 0.
# Example 2:
# Input:
# 5
# 4 2 0 1 6

# Output: 
# Yes
arr = [4,2,-3,1,6]

flag  = False
for i in range(len(arr)):
    sum = arr[i]

    for j in range(i+1,len(arr)):
        sum += arr[j]
        if sum==0:
            print("Yes")
            flag = True

    if flag:
        break
else:
    print("there sum is not zero")
