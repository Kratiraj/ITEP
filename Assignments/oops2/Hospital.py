"""7. Hospital Patient Record System
Problem

Create a patient management system.

Requirements

Each patient should contain:

patient id
name
disease
doctor assigned
Functionalities
Display patient details
Change doctor
Count total patients admitted
Additional Task

Create patient from formatted string using class method."""

class HPRS:
    ct=0
    def __init__(self,patientid,name,dieases,doc):
        self.__id=patientid
        self.__name=name
        self.__dieases=dieases
        self.__doc=doc
        HPRS.ct+=1

    def display(self):
        print("_"*50)
        print(f"Patient id : {self.__id}")
        print(f"Patient Name : {self.__name}")
        print(f"Dieases : {self.__dieases}")
        print(f"Doctor assigned : {self.__doc}")
        print("_"*50)

    def changedoc(self,doc):
        self.__doc=doc

    def countPatient(self):
        print(f"Number of Patient : {HPRS.ct}")

p1=HPRS(1,"ret","malaria","Dr.Rajesh")
p1.display()
p1.changedoc("Dr.Ramesh")
p1.display()

p2=HPRS(2,"wer","diarrehia","Dr.Tremb")
p1.countPatient()
