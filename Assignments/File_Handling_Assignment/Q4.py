# 4. Append User Input

# Using a+ mode:

# Ask user for a sentence
# Append it to a file
# Display complete file content



try:
    with open("4.txt","a+") as f:
        data = input("Enter data : ")
        f.write(data)
        f.seek(0)
        print(f.read())
except OSError as o:
    print("Error")