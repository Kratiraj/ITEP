# a 
# a b 
# a   c 
# a     d 
# a b c d e 
for i in range(1, 6):
    for j in range(1, i + 1):
        if j==1 or i==5 or i==j:
            print(chr(96 + j), end=" ")
        else:
            print(" ",end=" ")

    print()