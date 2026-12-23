#  Count the frequency of each character in a string.
#     Example: "hello" -> {'h': 1, 'e': 1, 'l': 2, 'o': 1}


s = "aabbcddee"
d = {}

for i in s:
    if i in d:
        d[i] += 1
    else:
        d[i] = 1

print(d)