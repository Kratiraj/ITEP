# 3. Create and Write

# Using w+ mode:

# Create a file named notes.txt
# Write 5 lines into it
# Read and display all lines

try:
    with open("note.txt","w+") as f:
        f.write("udhafl\nfnbawhfboi\nwhfouwegfowh\nriwfubwufawriophy\nhevbjkdfnaeru")
        f.seek(0)
        print(f.read())
        
except OSError as o:
    print("Error")