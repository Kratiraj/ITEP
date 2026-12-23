# Check whether the key "age" exists in a dictionary.
student = {"name":"k", "age":24}


for keys in student.keys():
    if keys=="age":
        print("Age key is found ")
        break
else:
    print("key not found")
