#A cube with an edge of 7 cm and a cuboid measuring 7 cm × 4 cm × 8 am are 
#kept on a table. Which shape has more volume? 

cube_edge = 7 
cuboid_length = 7
cuboid_breadth = 4
cuboid_height = 8

volume_of_cube = cube_edge**3

volume_of_cuboid = cuboid_length*cuboid_breadth*cuboid_height

max_volume = volume_of_cube-volume_of_cuboid
print(f"volume of cube is : {volume_of_cube}")
print(f"volume of cuboid is : {volume_of_cuboid}")
print(f"max volume is : {max_volume}")