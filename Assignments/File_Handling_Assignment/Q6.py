# 6. Replace Specific Word
# Using r+ mode:
# Replace every occurrence of:
# Python
# with:
# Java

try:
    with open("6.txt","r+") as f:
        data=f.read()
        f.seek(0)
        data=data.replace("Java","Python")

        print(data)


except OSError as o:
    print("Error")






