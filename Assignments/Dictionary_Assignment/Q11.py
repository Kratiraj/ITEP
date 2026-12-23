
# 11. Create a dictionary from two lists: one list contains keys and the
#     other contains values. Do not use zip()

keys = ["name", "age", "city"]
values = ["Rahul", 22, "Indore"]

d = {}

for i in range(len(keys)):
    d[keys[i]] = values[i]

print(d)