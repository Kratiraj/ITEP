# 18. Vehicle Insurance System
# Vehicle
# InsuredVehicle
# Car

# Calculate insurance amount.


class Vehicle():
    def __init__(self,company,name,model,price):
        self.company = company
        self.name = name
        self.model = model
        self.price = price

    def display(self):
        print(f"Company : {self.company}\nName : {self.name}\nModel : {self.model}\nPrice : {self.price}")

class InsuranceVehicle(Vehicle):
    def __init__(self,company,name,model,price,insurance_year):
        super().__init__(company,name,model,price)
        self.insurance_year = insurance_year
        # self.insurance_amount = insurance_amount

    def vehicleDisplay(self,price):
        self.display()
        print(f"Insurance Year : {self.insurance_year}")
        insurance_amount = price-price*0.75
        print(f"Insurance Amount : {insurance_amount}")


obj = InsuranceVehicle("BMW","X5" , 2025 ,9500000 ,5)
obj.vehicleDisplay(9500000)


        
