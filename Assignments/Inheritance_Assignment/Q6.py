# 6. Hospital Management

# Parent:

# HospitalStaff

# Child:

# Doctor
# Nurse
# Receptionist

# Implement duties().

from abc import ABC , abstractmethod

class Hospital(ABC):
    @abstractmethod
    def duties(self):
        print("Doctor's Responsibilities:")
        print("1. Check patients and diagnose diseases.")
        print("2. Prescribe medicines.")
        print("3. Perform surgeries and treatments.")
        print("4. Monitor patients' health.")
        print("5. Provide medical advice.")

class Doctor(Hospital):
    def duties(self):
        print("Nurse's Responsibilities:")
        print("1. Take care of patients.")
        print("2. Give medicines and injections.")
        print("3. Check blood pressure and temperature.")
        print("4. Follow doctor's instructions.")
        print("5. Maintain patient health records.")

class Nurse(Hospital):
    def duties(self):
        print("Receptionist's Responsibilities:")
        print("1. Register new patients.")
        print("2. Book appointments.")
        print("3. Manage patient records.")
        print("4. Handle phone calls.")
        print("5. Manage billing and payments.")



class Receptionist(Hospital):
    def duties(self):
        pass


doc = Doctor()
doc.duties()

print("-"*50)

nur = Nurse()
nur.duties()

print("-"*50)
rec = Receptionist()
rec.duties()
