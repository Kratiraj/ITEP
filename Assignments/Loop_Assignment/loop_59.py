# Q59) WAP to find out the sum of all integer between 100 and 200 which are divisible by 9.
total=0
for i in range(100,201):
    if i%9==0:
        total=total+i
print("Sum =",total)
