# Count pair with given sum.
# Given an array of N integers, and an integer K, find the number of pairs of elements in the array whose sum is equal to K.
arr = [1, 5, 7, 1]
count = 0 
target = int(input("Target Value is : "))


for i in range(len(arr)-1):
    for j in range(i+1,len(arr)):
        if arr[i]+arr[j]==target:
            count+=1


print(count)