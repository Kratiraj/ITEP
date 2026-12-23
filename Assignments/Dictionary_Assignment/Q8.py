# Calculate the sum of all numeric values in a dictionary.

student = {
    "name":"Kratiraj",
    "age":20,
    "marks":80,
    "city":"sehore"

}
sum=0
for value in student.values():
    if str(value).isdigit():
        sum+=value

print(sum)

