#How many tiles of length 5 cm and breadth 8 cm are needed to tile the floor of 
#a bed room 200 cm long and 400 cm wide?

floor_long = 200
floor_wide = 400

tile_length = 5
tile_breadth = 8

area_tile = tile_length*tile_breadth
area_floor = floor_long*floor_wide

number_tiles= area_floor/area_tile
print(f"tiles required : {number_tiles}")