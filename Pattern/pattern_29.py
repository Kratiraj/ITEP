n = int(input("Enter the value:"))
# *
# **
# * *
# *  *
# *****
for i in range(1,n+1):
    for j in range(1,i+1):
        if j==2 and i==3 or i==4 and j==2 or i==4 and j==3:
            print(" ",end="")
        else:
            print("*",end="")
    print()

print("-"*50)
# 1
# 12
# 1 3
# 1  4
# 12345
for i in range(1,n+1):
    for j in range(1,i+1):
        if j==2 and i==3 or i==4 and j==2 or i==4 and j==3:
            print(" ",end="")
        else:
            print(j,end="")
    print()

print("-"*50)
# 1
# 22
# 3 3
# 4  4
# 55555

for i in range(1,n+1):
    for j in range(1,i+1):
        if j==2 and i==3 or i==4 and j==2 or i==4 and j==3:
            print(" ",end="")
        else:
            print(i,end="")
    print()

print("-"*50)
# A
# AB
# A C
# A  D
# ABCDE
for i in range(1,n+1):
    for j in range(1,i+1):
        if j==2 and i==3 or i==4 and j==2 or i==4 and j==3:
            print(" ",end="")
        else:
            print(chr(64+j),end="")
    print()

print("-"*50)

# a
# bc
# d e
# f  g
# hijkl
x=1
for i in range(1,n+1):
    for j in range(1,i+1):
        if j==2 and i==3 or i==4 and j==2 or i==4 and j==3:
            print(" ",end="")
        else:
            print(chr(96+x),end="")
            x+=1
    print()

print("-"*50)
# * 
# * * 
# * @ * 
# * @ @ * 
# * * * * * 
for i in range(1,n+1):
    for j in range(1,i+1):
        if j==2 and i==3 or i==4 and j==2 or i==4 and j==3:
            print("@",end=" ")
        else:
            print("*",end=" ")
            
    print()