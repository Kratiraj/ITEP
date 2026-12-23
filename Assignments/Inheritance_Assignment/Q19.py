#  Mobile Phone Hierarchy
# Phone
# Smartphone
# AndroidPhone

# Add Android features.

class phone:

    def __init__(self,brand,model):
        self.brand = brand
        self.model = model

    def display_phone(self):
        print(f"Brand : {self.brand}\nModel : {self.model}")


class SmartPhone(phone):
    def __init__(self,brand,model,software,price):
        super().__init__(brand,model)
        self.software = software
        self.price = price

    def display_Smartphone(self):
        self.display_phone()
        print(f"Software : {self.software}\nPrice : {self.price}")


class AndroidPhone(SmartPhone):
    def __init__(self, brand, model, software, price,camera,battery,google_account):
        super().__init__(brand, model, software, price)
        self.camera = camera
        self.battery = battery
        self.google_account = google_account

    def display_android(self):
        self.display_Smartphone()
        print(f"Camera : {self.camera}\nBattery : {self.battery}\nGoogle_Account : {self.google_account}")


obj = AndroidPhone("MI", 2025 , "Andriod OS" , 32000 , "50MP" , "5500Mah" , "abc@123")
obj.display_android()