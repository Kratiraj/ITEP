# Find the number of key-value pairs in a dictionary without using len().

student = {
    "name":"Kratiraj",
    "age":24,
    "marks":85,
    "city":"sehore"

}
count=0
for key in student.keys():
    if key in student:
        count+=1

print(count)

