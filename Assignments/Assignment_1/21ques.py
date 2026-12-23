#A brick measures 15 cm in length, 8 cm in breadth and 5 cm in height. How 
#many bricks will be used to make a wall of length 15 m, breadth 10 m and height 8 
#metres? 


length_brick =15
breadth_brick = 8
height_brick = 5

volume_brick = (length_brick*breadth_brick*height_brick)
print(f"volume of brick in cm is : {volume_brick}")

length_wall=15
breadth_wall = 10
height_wall = 8

volume_wall = ((length_wall*100)*(breadth_wall*100)*(height_wall*100))

print(f"volume of wall in cm is : {volume_wall}")

number_bricks_used = (volume_wall/volume_brick)

print(f"number of bricks used in a wall : {number_bricks_used}")