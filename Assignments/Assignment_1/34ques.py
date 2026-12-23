# A wooded area is in the shape of a a trapezoid whose bases measure 128 m 
#and 92 m and its height is 40 m. A 4 m wide walkway is constructed which runs 
#perpendicular to the two bases. Calculate the area of the wooded area after the 
#addition of the walkway. 

base_one = 128
base_two = 92
height = 40

walkway = 4

area_trapezoid = (0.5*(base_one+base_two)*height)
walk_area = height*walkway

area_wooded_area = area_trapezoid + walk_area
print(f"total area : {area_wooded_area}")