# Find the first repeating element in array of integers
#
arr = [10, 5, 3, 4, 3, 5, 6]

count=0
for i in  range(len(arr)-1):
    for j in range(i+1,len(arr)):
        if arr[i]==arr[j]:
            count+=1
            print(arr[j])
            break
    if count==1:
        break
