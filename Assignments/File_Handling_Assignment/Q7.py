# 7. Copy File Content

# Using file modes:

# Read one file
# Write contents into another file

try:
    with open("7.txt","w+") as f:
        data = f.write("Data is .........")
        f.seek(0)
        data=f.read(data)
        print(data)
except OSError as a:
    print("Error")

try:
    with open("7.1.txt","w+") as f:
        data1 = f.write(data)
        f.seek(0)
        data1=f.read(data1)
        print(data1)
except OSError as a:
    print("Error")
