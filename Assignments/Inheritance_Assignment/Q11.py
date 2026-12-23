# 11. Company Hierarchy
# Person
# Employee(Person)
# Manager(Employee)

# Display company hierarchy.


class Person:
    def display_person(self):
        print("I am a Person")

class Employee(Person):
    def display_employee(self):
        print("I am an Employee")

class Manager(Employee):
    def display_manager(self):
        print("I am a Manager")


obj = Manager()

obj.display_person()
obj.display_employee()
obj.display_manager()