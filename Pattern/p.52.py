
#  123456
#   1___5
#    1__4
#     1_3
#      12
#       1
n=int(input("Value is :"))
for i in range(1,n):
    for k in range(1,i+1):
        print(end=" ")
    for j in range(1,n+1-i):
        if(j==1 or j==n-i or i==1 ):
         print(j,end="")
        else:
           print("_",end="")
   
    print()