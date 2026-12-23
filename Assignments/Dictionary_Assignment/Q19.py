
# 19. Find all duplicate elements in a list and their frequencies.
arr = [1, 2, 3, 2, 4, 1, 2, 5, 3]
d = {}

for i in arr:
    if i in d:
        d[i] += 1
    else:
        d[i] = 1


print(d)
for i in d:
    if d[i] > 1:
        print(i, ":", d[i])