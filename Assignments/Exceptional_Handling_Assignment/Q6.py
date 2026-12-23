# Q6. Thread with arguments

# Create a function that accepts:
# - Student name.
# - Roll number.
# - Marks.
# Execute the function using a thread and pass arguments using args.
from threading import Thread

def student(name,roll_no,marks):
    print(f"Name : {name}")
    print(f"Roll No : {roll_no}")
    print(f"Marks : {marks}")

s = Thread(target=student,kwargs=["kratiraj",25,98])

s.start()