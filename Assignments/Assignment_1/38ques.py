#The cylinder has a volume of 1287. The base has a radius 10. What is the area of 
#the surface of the cylinder?

volume_cyclinder = 1287
radius = 10

height = ((volume_cyclinder*7)/(22*radius*radius))

area_cyclinder = (2*(22/7)*radius*(radius+height))

print(f"height is : {height}\narea of cyclinder : {area_cyclinder}")

