#   *   * 
#   *   * 
#   *   * 
#   *   * 
#     * 

for i in range(1,7):
    for j in range(1,5):
        if (i<5 and j==1) or (j==3 and i<5) or (i==5 and j==2):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()