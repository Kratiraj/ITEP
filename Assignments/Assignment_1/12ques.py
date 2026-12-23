#Find the area of a right angled triangle whose hypotenuse is 13 cm and one of 
#its sides containing the right angle is 12 cm. Find the length of the other side. 

hypotenuse = 13
perpendicular = 12 
base = (((hypotenuse**2)-(perpendicular**2))**0.5)
print(base)

area = (0.5*perpendicular*base)
print(area)
