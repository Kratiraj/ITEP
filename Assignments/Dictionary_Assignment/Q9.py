# Find the key associated with the largest value in a dictionary.

marks = {
    "phy":85,
    "chm":92,
    "math":100,
    "hindi":56
}
max_key=""
max=0
for key,value in marks.items():
    if value>max:
        max=value
        max_key=key

print(max_key)


