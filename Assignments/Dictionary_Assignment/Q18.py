# Find the first non-repeating character in a string using a dictionary.

s = "hheellooj"
d = {}

for i in s:
    if i in d:
        d[i] += 1
    else:
        d[i] = 1

print(d)


# for key,value in d.items():
#     if value==1:
#         print(f"{key} is not repeating")
#         break
# else:
#     print("No repetation")

for key in s:
    if d[key] == 1:
        print(key)
