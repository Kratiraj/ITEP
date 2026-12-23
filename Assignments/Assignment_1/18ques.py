#Ron jogs around a rectangular park of length 50 m and breadth 30 m. If he 
#takes 10 rounds of the park each day, how much distance does he cover in a day 
#in km?
length = 50
breadth = 30

perimeter_of_rectangle = (2*(length+breadth))

round_each_day = 10
total_area_covered_in_day = ((perimeter_of_rectangle*round_each_day)/1000)

print(f"total kilometer runs in a day : {total_area_covered_in_day}")