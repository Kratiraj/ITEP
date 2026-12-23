# 1. Read and Modify First Word

# Using r+ mode:

# Create a file containing:

# Hello World
# Replace Hello with Hi

try:
    with open("1.txt","w") as f:
        f.write("Hello World")
    with open("1.txt", "r+") as f:
        data = f.read()
        print("Original data:", data)

        new_data = data.replace("Hello", "Hi")

        f.seek(0)       # Move cursor to beginning
        f.write(new_data)
        f.truncate()    # Remove leftover old characters

        print("After Replace:", new_data)

except OSError as o:
    print("Error:", o)