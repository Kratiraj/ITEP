# 2. Count Characters

# Using r+ mode:

# Open a file
# Read all contents
# Print total number of characters

try:
    with open("1.txt","r+") as f:
        data = f.read()
        print(data)
        data = data.replace(" ","").replace("\n","")
        count = len(data)
        

        print(f"Count : {count}")
except OSError as o:
    print("Error")

