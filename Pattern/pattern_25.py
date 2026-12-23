# A 
# B C D 
# E F G H I 
# J K L M N O P 

n = int(input("Enter Value :"))
x=1
for i  in range(1,n+1,2):
    for j in range(i):
        print(chr(64+x),end=" ")
        x=x+1
    print()