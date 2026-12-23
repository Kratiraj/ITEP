#Write a Python program to input basic salary of an employee and calculate its Gross salary according to following: Basic Salary <= 10000 : HRA = 20%, DA = 80% 
#Basic Salary <= 20000 : HRA = 25%, DA = 90% 
#Basic Salary > 20000 : HRA = 30%, DA = 95% 
basic = int(input("Enter basic salary: "))

if basic <= 10000:
    hra = basic * 0.2
    da = basic * 0.8

elif basic <= 20000:
    hra = basic * 0.25
    da = basic * 0.9

else:
    hra = basic * 0.3
    da = basic * 0.95

gross_salary = basic + hra + da

print("Basic Salary:", basic)
print("Gross Salary:", gross_salary)
