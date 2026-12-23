#  Sort a dictionary by its values in ascending order.
d = {'a': 30, 'b': 10, 'c': 20}

keys = list(d.keys())

for i in range(len(keys)):
    for j in range(i + 1, len(keys)):
        if d[keys[i]] > d[keys[j]]:
            keys[i], keys[j] = keys[j], keys[i]

result = {}

for i in keys:
    result[i] = d[i]

print(result)