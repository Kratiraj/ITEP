# 8. Line Number Writer

# Using a+ mode:

# Append lines like:

# 1. Apple
# 2. Mango
# 3. Banana

# Automatically maintain numbering.

try:
    with open("8.txt", "a+") as f:

        f.seek(0)
        data = f.readlines()

        n = len(data) + 1

        for i in range(4):
            line = input("Enter data: ")
            f.write(f"{n}. {line}\n")
            n += 1

        f.seek(0)
        print("\nFile Contents:")
        print(f.read())

except OSError as a:
    print("Error:", a)