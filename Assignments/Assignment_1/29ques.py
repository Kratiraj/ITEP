#How many square tiles of side 10 cm will be required to tile a floor measuring 
#800 cm by 900 cm?
sides = 10
square_tiles = sides**2

floor_length = 800
floor_breadth = 900


square_tiles_need = ((floor_length*floor_breadth)//square_tiles)

print(f"square tiles requiired : {square_tiles_need}")