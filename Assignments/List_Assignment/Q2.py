#Q.2 Find minimum and maximum element in array

arr=[3,4,6,78,9]

min = arr[0]
max = arr[0]

for i in arr:
    if i<=min:
        min=i
    if i>=max:
        max=i

print(f"Minimum Value is {min}\nMaximum Value is {max}")