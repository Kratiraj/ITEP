# 17. Online Course Platform
# Course
# ProgrammingCourse
# PythonCourse

# Add certification system.

class Course:
    def __init__(self,name,email,id,duration):
        self.__name = name
        self.__email = email
        self.__id = id
        self.__duration = duration

    def display(self):
        print(f"Name : {self.__name}\nEmail : {self.__email}\nID : {self.__id}\nDuration : {self.__duration}")


class ProgrammingCourse(Course):
    def __init__(self, name, email, id, duration,language):
        super().__init__(name, email, id, duration)
        self.__language = language


    def display_programming(self):
        self.display()
        print(f"Language : {self.__language}")


class pythonCourse(ProgrammingCourse):
    def __init__(self, name, email, id, duration, language,marks):
        super().__init__(name, email, id, duration, language)
        self.__marks = marks

    def pythonDisplay(self,marks):
        self.display_programming()
        print(f"Marks : {self.__marks}")
        if marks >= 60:
            print("Congratulations! Certificate Awarded.")
        else:
            print("Sorry! Certificate Not Awarded.")


obj = pythonCourse("Kratiraj","abc@123",100,365,"Data Analyst",90)
obj.pythonDisplay(90)