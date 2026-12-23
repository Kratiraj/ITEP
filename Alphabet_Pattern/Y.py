#   *       * 
#     *   *   
#       *     
#       *     
#       *  

for i in range(1,6):
    for j in range(1,6):
        if (i==j and i<4) or (i+j==6 and i<4) or (i>3 and j==3):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()