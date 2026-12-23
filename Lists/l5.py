l1= [1,4,6,8,9]

l = 0
r = len(l1)-1

while l<r:
    l1[l],l1[r]=l1[r],l1[l]
    l+=1
    r-=1

print(l1)