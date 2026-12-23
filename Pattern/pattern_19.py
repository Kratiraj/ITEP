n = int(input("Enter Number :"))

for i  in range(n,0,-1):
    for j in range(n,i-1,-1):
        print(j,end=" ")
    print()



# 1 
# 1 2 3 
# 1 2 3 4 5 
# 1 2 3 4 5 6 7 
# 1 2 3 4 5 6 7 8 9 


for i  in range(1,n+1,2):
    for j in range(1,i+1):
        print(j,end=" ")
        
    print()

# 1
# 222
# 33333
# 4444444
# 555555555

for i in range(1,n+1):
    for j in range(1, 2*i):
        print(i,end=" ")
    print()