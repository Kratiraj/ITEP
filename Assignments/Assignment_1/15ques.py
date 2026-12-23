#Shelly has a rectangular garden of length 22 m and breath 15 m. Her friend 
#Rachel has a square garden of side 21 m. Whose garden is bigger and by how 
#much?

shelly_garden_length = 22
shelly_garden_breadth = 15

rachel_square_garden_side = 21

area_of_shelly_rectangular_garden = shelly_garden_length*shelly_garden_breadth

area_of_rachel_square_garden = rachel_square_garden_side **2

print(f"area of shelly garden : {area_of_shelly_rectangular_garden}")
print(f"area of rachel garden : {area_of_rachel_square_garden}")

biggest_garden = area_of_rachel_square_garden-area_of_shelly_rectangular_garden

print(f"biggest garden is : {biggest_garden} ")

