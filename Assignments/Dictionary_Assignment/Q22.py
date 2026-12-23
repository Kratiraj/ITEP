# Find the common keys between two dictionaries.

d1 = {'a': 10, 'b': 20, 'c': 30}
d2 = {'b': 5, 'c': 7, 'd': 15}

common = []

for i in d1:
    if i in d2:
        common.append(i)

print(common)