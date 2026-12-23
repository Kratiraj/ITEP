#How many bricks will be required to lay a path 120 m long and 2.4 m breadth if 
#a brick is 24 cm long and 15 cm wide?
Path_length = 120 
Path_breadth = 2.4 
Brick_length = 24 
Brick_breadth = 15 

area_path = ((Path_length*100)* (Path_breadth*100))

area_brick = (Brick_length*Brick_breadth)

number_brick = area_path/area_brick

print(f"number of bricks : {number_brick}")
