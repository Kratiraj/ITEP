# * * * * * 
# # # # # 
# * * * 
# # # 
# * 

n = int(input("Enter Value :"))

for i in range(n,0,-1):
    for j in range(1,i+1):
        if i%2==1:
            print("*",end=" ")
        else:
            print("#",end=" ")
    print()