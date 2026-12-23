# A
# BCD
# EFGHI
# JKLMNOP
n = int(input("Enter the value:"))

x=1
for i in range(1, n + 1,2):

    for j in range(1,i+1):
        print(chr(64+x), end=" ")
        x += 1

    print()

