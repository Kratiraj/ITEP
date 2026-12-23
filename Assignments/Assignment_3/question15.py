#Write a java program to accept the cost price of a bike
#    and display the road tax to be paid according to the 
#    following criteria.
#    Cost Price(In Rs)		Tax
#     > 100000			 15%
#     >50000 and <=100000	 10%
#     <=50000			 5%			

bike_price = int(input("Enter cost price of bike: "))

if bike_price > 100000:
    tax = bike_price * 0.15
elif bike_price > 50000:
    tax = bike_price * 0.1
else:
    tax = bike_price * 0.05

print(f"Road Tax to be paid: {tax}")