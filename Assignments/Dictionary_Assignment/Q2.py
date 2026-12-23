# Given a dictionary of student details, print each key and value on a
# separate line.

student =  {"name":["yash","Kratiraj","KP"] , "age":[25,23,22], "marks":[90,85,56]
     }



# for keys in student.keys():
#     print(keys,":",student[keys])

# for keys,values in student.items():
#     print(keys,values)



print("name","age","marks")
for i in range(len(student["name"])):
    print(student["name"][i],student["age"][i],student["marks"][i])
