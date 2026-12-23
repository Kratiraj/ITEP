# How many tiles whose length and breadth are 13 cm and 7 cm respectively are 
# needed to cover a rectangular region whose length and breadth are 520 cm and 
# 140 cm? 

length_Of_Tiles = 13
breadth_Of_Tiles = 7

area_Of_Tiles = (length_Of_Tiles * breadth_Of_Tiles)

length_Of_rectangle = 520
breadth_Of_rectangle = 140

area_Of_rectangle = (length_Of_rectangle * breadth_Of_rectangle)

print(f"area of tiles = {area_Of_Tiles}")
print(f"Area of rectangle = {area_Of_rectangle}")

total_tiles_used = (area_Of_rectangle//area_Of_Tiles)

print(f"Total Tiles Used in rectangular area = {total_tiles_used}")