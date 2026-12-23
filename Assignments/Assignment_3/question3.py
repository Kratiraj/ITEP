#.A company decided to give bonus of 5% to employee if his/her year of service is more than 5 years.
#Ask user for their salary and year of service and print the net bonus amount.
#employee = input("name of employee : ")
salary = int(input("Salary of employee : "))
Employee_Service_year = int(input("Year of service : "))

net_bonus = salary+(salary*0.05)
if Employee_Service_year>5:
    print(f"After five year of service get net bouns {net_bonus}")
else:
    print(f"Year of service is {Employee_Service_year} year so salay is {salary}")



