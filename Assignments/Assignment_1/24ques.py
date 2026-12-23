#How many bricks each 25 cm long, 10 cm wide and 7.5 cm thick will be 
#required for a wall 20 m long, 2 m high and 0.75 m thick? If bricks sell at $900 per 
#thousand what will it cost to build the wall?

brick_long = 25
brick_wide = 10
brick_thick = 7.5

volume_brick = (brick_long*brick_wide*brick_thick)
wall_long = 20
wall_high = 2
wall_thick = 0.75

volume_wall = ((wall_long*100)*(wall_high*100)*(wall_thick*100))

print(f"volume of brick : {volume_brick}")
print(f"volume of wall : {volume_wall}")

number_bricks = volume_wall/volume_brick

bricks_per_thousand = number_bricks/1000

print(f"number of bricks : {number_bricks} \n bricks per thousanr :{bricks_per_thousand}")

costs = 900
wall_cost = bricks_per_thousand*costs
print(f"cost of the wall is : {wall_cost}")