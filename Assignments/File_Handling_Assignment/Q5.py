# 5. Cursor Position Practice

# Using tell() and seek():

# Write data to a file
# Print cursor position after each operation
# Move cursor to different locations
# Intermediate Level


try:
    with open("5.txt","w+") as f:
        print(f.tell())
        f.write("bfubsuf\nfweiufhuwehfo\nuweiufuieh\nhowehoiwe\n")
        print(f.tell())

        f.seek(0)
        print(f.read())
except OSError as o:
    print("Error")