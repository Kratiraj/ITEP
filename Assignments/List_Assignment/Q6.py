#  Find occurance of an integer number in array.

arr = [2,5,2,7,2,9,2,2,2,2,2,5,5,5,1,7,8,2]
occ = int(input("Occurence of number : "))
count = 0

print(len(arr))
for i in arr:
    if i==occ:
        count+=1

print(count)
