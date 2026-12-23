# 1 
# 2 3 
# 4 5 6 
# 7 8 9 10 
# 11 12 13 14 15 a

n = int(input("Enter Number :"))
x=1
for i  in range(1,n+1):
    for j in range(1,i+1):
        print(x,end=" ")
        x=x+1
    print()