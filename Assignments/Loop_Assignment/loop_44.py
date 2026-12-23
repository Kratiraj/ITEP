# Q44) WAP to interchange first and last digit of a number.
n=int(input("Enter number: "))

last=n%10
temp =n
place =1

while temp>10:
    temp = temp//10
    place = place*10


first = temp

middle = (n%place)//10
result = (last*place)+(middle*10)+first

print("After interchange =", result)