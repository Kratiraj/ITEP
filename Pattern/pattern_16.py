# a 
# b c 
# d e f 
# g h i j 

n = int(input("Enter Number :"))
x=1
for i  in range(1,n+1):
    for j in range(1,i+1):
        print(chr(96+x),end=" ")
        x=x+1
    print()