#   * * * * *  * * * * * 
#   * * * *    * * * * 
#   * * *      * * * 
#   * *        * * 
#   *          * 

n= int(input("Enter the number :"))

for i in range(n):
    for j in range(2*n+1):
        if j<n-i or j>n+i:
            print("* ", end="")
        else:
            print(" ",end="")
    print()

