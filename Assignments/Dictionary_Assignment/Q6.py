# Remove a key from a dictionary using pop(). Handle the case where the
# key does not exist.

data = {
    "name":"Kratiraj",
    "age":24,
    "marks":85

}

student= {
    "name":"Kratiraj",
    "age":24,
    "marks":85

}

# for key in student.keys():
#     if key=="age":
#         student.pop("age","Not Found")

# print(student)
        
# else:
#     print("key not found")

# print(student)
key = "age"
found = False

for k in data:
    if k == key:
        data.pop(k)
        found = True
        break

if found:
    print("Key removed successfully")
else:
    print("Key does not exist")

print(data)
