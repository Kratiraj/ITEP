# 14. Multiple Inheritance Example

# Classes:

# Father
# Mother
# Child(Father, Mother)

# Access methods from both.
class father():
    def father_do(self):
        print("I am his father")

class mother():
    def mom(self):
        print("I am mother")

class child(father,mother):
    def child_name(self):
        print("I am a child")

obj = child()
obj.father_do()
obj.mom()
obj.child_name()
