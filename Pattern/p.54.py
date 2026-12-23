# ABCDE
#   A__D
#    A_C
#     AB
#      A
n=int(input("Number is : "))
for i in range(1,n):
    for k in range(1,i+1):
        print(end=" ")
    t=65
    for j in range(1,n+1-i):
        if(j==1 or j==n-i or i==1 ):
         print(chr(t),end="")
        else:
           print("_",end="")
        t+=1
   
    print()