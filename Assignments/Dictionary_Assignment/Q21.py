#  Combine two dictionaries by adding the values of common keys.
#     Example: {'a': 10, 'b': 20} and {'b': 5, 'c': 7}
#     Expected: {'a': 10, 'b': 25, 'c': 7}

d1 = {'a': 10, 'b': 20}
d2 = {'b': 5, 'c': 7}

result = d1.copy()

for i in d2:
    if i in result:
        result[i] += d2[i]
    else:
        result[i] = d2[i]

print(result)
