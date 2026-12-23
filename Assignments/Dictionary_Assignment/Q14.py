# Copy a dictionary into another dictionary. Explain whether changing a
#     nested object in the copy can affect the original.


student = {"name": "Rahul", "age": 20}

new_student = student.copy()
new_student["age"] = 25

print(student)
print(new_student)