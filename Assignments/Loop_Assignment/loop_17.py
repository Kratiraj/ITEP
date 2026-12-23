# Q17) 1 2 4 7 11 16 ... n terms.
n=int(input("Enter number of terms: "))
value=1
difference=1
for i in range(n):
    print(value,end=" ")
    value=value+difference
    difference=difference+1
print()
