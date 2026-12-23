#A square garden with a side length of 150 m has a square swimming pool in the 
#very centre with a side length of 25 m . Calculate the area of the garden.

side_garden = 150
side_swimming_pool = 25

area_garden = side_garden**2
area_pool = side_swimming_pool**2

total_garden_area = area_garden - area_pool

print(f"area of a garden is : {total_garden_area}")