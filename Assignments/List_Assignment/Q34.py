# Write a java program to implement linear search

arr = [10,25,30,45,50,68,90,200,456,78]

target = int(input("Target Value Is : "))

for i in range(len(arr)):
    if arr[i]==target:
        print(f"Index of target value {target} is : {i}")


    