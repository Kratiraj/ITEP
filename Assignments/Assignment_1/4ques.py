#Find the cost of tiling a rectangular plot of land 300 m long and 150 m wide at 
#the rate of $6 per hundred square m. 

length_Of_land = 300
breadth_Of_land = 150

area_Of_land_per_Hundred_Square = ((length_Of_land * breadth_Of_land)//100)

print(f"area of land = {area_Of_land_per_Hundred_Square}")

rate_Of_Per_Hundred_square = 6

total_cost = (area_Of_land_per_Hundred_Square*rate_Of_Per_Hundred_square)
print(total_cost)

