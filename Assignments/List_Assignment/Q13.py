# Find common elements in three sorted arrays.
# Given three arrays sorted in increasing order. Find the elements that are common in all three arrays.
# Note: can you take care of the duplicates without using any additional Data Structure?




a = [1, 5, 10, 20, 40, 80]
b = [6, 7, 20, 80, 100]
c = [3, 4, 15, 20, 30, 70, 80, 120]

common = []

# for x in a:
    # if x in b and x in c:
        # common.append(x)
# 
# print("Common elements:", common)
i=0
j=0
k=0
while i<len(a) and j<len(b) and k<len(c):
    if a[i]==b[j]==c[k]:
        common.append(a[i])
        i+=1
        j+=1
        k+=1
    elif a[i]<b[j]:
        i+=1
    elif b[j]<c[k]:
        j+=1
    else:
        k+=1


print(common)
