
# 20. Reverse a dictionary so that values become keys and keys become values.
#     Assume all values are unique.

d = {
    "name":"kratiraj",
    "age":21,
    "marks":67
}

result = {value:key for key,value in d.items()}
print(result)