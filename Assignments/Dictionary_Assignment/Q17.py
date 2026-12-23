# Count the frequency of each number in a list.
#     Example: [1, 2, 2, 3, 1, 2] -> {1: 2, 2: 3, 3: 1}


a=[1,2,2,3,1,2]
s={}
for i in a:
    if i in s:
        s[i] += 1
    else:
        s[i] = 1
print(s)