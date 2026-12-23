
# 24. Group a list of words according to their length.
#     Example: ["cat", "apple", "dog", "mango"]
#     Expected groups: 3 -> ["cat", "dog"], 5 -> ["apple", "mango"]

words = ["cat", "apple", "dog", "mango"]

d = {}

for i in words:
    length = len(i)

    if length in d:
        d[length].append(i)
    else:
        d[length] = [i]

print(d)
