Name = input("Enter the name of customer : ")
Gender = input("Enter the gender of customer : ")

# items

#Price of the items
price_item_1=10
price_item_2=20
price_item_3=30
price_item_4=40
price_item_5=50
price_item_6=60
price_item_7=70
price_item_8=80
price_item_9=90
price_item_10=100

# Quantity of the item 

Quantity_item_1 = int(input("Enter the quantity of item 1 : "))
Quantity_item_2 = int(input("Enter the quantity of item 2 : "))
Quantity_item_3 = int(input("Enter the quantity of item 3 : "))
Quantity_item_4 = int(input("Enter the quantity of item 4 : "))
Quantity_item_5 = int(input("Enter the quantity of item 5 : "))
Quantity_item_6 = int(input("Enter the quantity of item 6 : "))
Quantity_item_7 = int(input("Enter the quantity of item 7 : "))
Quantity_item_8 = int(input("Enter the quantity of item 8 : "))
Quantity_item_9 = int(input("Enter the quantity of item 9 : "))
Quantity_item_10 = int(input("Enter the quantity of item 10 : "))

# Total price of itmes

total_items_price_1 = Quantity_item_1 * price_item_1
total_items_price_2 = Quantity_item_2 * price_item_2
total_items_price_3 = Quantity_item_3 * price_item_3
total_items_price_4 = Quantity_item_4 * price_item_4
total_items_price_5 = Quantity_item_5 * price_item_5
total_items_price_6 = Quantity_item_6 * price_item_6
total_items_price_7 = Quantity_item_7 * price_item_7
total_items_price_8 = Quantity_item_8 * price_item_8
total_items_price_9 = Quantity_item_9 * price_item_9
total_items_price_10 = Quantity_item_10 * price_item_10

#  items
'item_1' , 'item_2' ,'item_3' , 'item_4' , 'item_5' , 'item_6' , 'item_7' , 'item_8' , 'item_9' , 'item_10'


After_Dis_Quantity_1 = total_items_price_1-(total_items_price_1*0.05)
if Quantity_item_1>4:
    print(After_Dis_Quantity_1 )



After_Dis_Quantity_5 = total_items_price_5-(total_items_price_5*0.1)
if Quantity_item_5>0:
    print(After_Dis_Quantity_5)

After_Dis_Quantity_10 = total_items_price_10-(total_items_price_10*0.15)
if Quantity_item_10>0:
    print(After_Dis_Quantity_10)


total_bill = total_items_price_1 + total_items_price_2 + total_items_price_3 + total_items_price_4 + total_items_price_5 + total_items_price_6 + total_items_price_7 + total_items_price_8 + total_items_price_9 + total_items_price_10

if total_bill>10000:
    print(total_bill - (total_bill * 0.15))
elif total_bill>=5000 and total_bill<10000:
    print(total_bill - (total_bill * 0.1))


total_bill_gst = total_bill + (total_bill*0.1)
carry_bag = input("Yes or No = ")
if (carry_bag == 'Yes'):
    print(total_bill_gst +10)
else:
    print(total_bill_gst )

if Gender == 'male':
    print("Gift them leather wallet")
else:
    print("Gift them cadbarory")



print("--------------------------------------------------------------")
print("                    DMart                  ")
print(f"Name={Name}                      Date=14/09/2026")
print("--------------------------------------------------------------")
print(f"Item\t Quantity\t Total_price\t Afert_Discount")
print(f"item_1\t\t{Quantity_item_1}\t\t{total_items_price_1}\t\t{After_Dis_Quantity_1}"     )
print(f"item_2\t\t{Quantity_item_2}\t\t{total_items_price_2}\t\t{total_items_price_2}"     )
print(f"item_3\t\t{Quantity_item_3}\t\t{total_items_price_3}\t\t{total_items_price_3}"     )
print(f"item_4\t\t{Quantity_item_4}\t\t{total_items_price_4}\t\t{total_items_price_4}"     )
print(f"item_5\t\t{Quantity_item_5}\t\t{total_items_price_5}\t\t{After_Dis_Quantity_5}"     )
print(f"item_6\t\t{Quantity_item_6}\t\t{total_items_price_6}\t\t{total_items_price_6}"     )
print(f"item_7\t\t{Quantity_item_7}\t\t{total_items_price_7}\t\t{total_items_price_7}"     )
print(f"item_8\t\t{Quantity_item_8}\t\t{total_items_price_8}\t\t{total_items_price_8}"     )
print(f"item_9\t\t{Quantity_item_9}\t\t{total_items_price_9}\t\t{total_items_price_9}"     )
print(f"item_10\t\t{Quantity_item_10}\t\t{total_items_price_10}\t\t{After_Dis_Quantity_10}"     )

print("-----------------------------------------------------------------------------------")

print(f"Total_bill = {total_bill}\t\ttotal_bill_gst ={total_bill_gst}")


print(f"-------------------------Thank You To Visit Dmart----------------------------------")
