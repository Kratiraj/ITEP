# max or min or swapp

x = [[1,2,3,4],
     [5,6,8,9],
     [2,6,7,8]]

min=0
temp=0
r=0
s=0
for i in range(len(x)):
    sum=0
    for j in range(len(x[i])):
           sum=sum+x[i][j]
    if (temp<sum):
        temp=sum
        r=i
    if (i==0):
        min=sum
        s=i
    elif (min>sum):
        min=sum
        s=i
    print()

x[r],x[s]=x[s],x[r]
print("max=",temp,r)
print("min=",min,s)
print(x)

