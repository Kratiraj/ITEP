# 666666
#   5___5
#    4__4
#     3_3
#      22
#       1

n=int(input("Number is : "))


for i in range(1,n):
    for k in range(1,i+1):
        print(end=" ")
    for j in range(1,n+1-i):
        if(j==1 or j==n-i or i==1 ):
         print(n-i,end="")
        else:
           print("_",end="")
   
    print()