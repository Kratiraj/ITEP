
# * * * * *  * * * * * 
# * * * *    * * * * 
# * * *      * * * 
# * *        * * 
# *          * 
# *          * 
# * *        * * 
# * * *      * * * 
# * * * *    * * * * 
# * * * * *  * * * * * 

n= int(input("Enter the value : "))

for i in range(n):
    for j in range(2*n+1):
        if j<n-i or j>n+i:
            print("* ",end="")
        else:
            print(" ",end="")

    print() 

for k in range(n):
    for l in range(n*2+1):
        if l<=k or l>=n*2-k:
            print("* ",end="")
        else:
            print(" ",end="")

    print()

# ***** *****
# ****   ****
# ***     ***
# **       **
# *         *
# *         *
# **       **
# ***     ***
# ****   ****
# ***** *****

for i in range(n):
    for j in range(2*n+1):
        if j<n-i or j>n+i:
            print("*",end="")
        else:
            print(" ",end="")

    print() 

for k in range(n):
    for l in range(n*2+1):
        if l<=k or l>=n*2-k:
            print("*",end="")
        else:
            print(" ",end="")

    print()