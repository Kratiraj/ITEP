# Q16) -6 -3 0 3 6 9 ... n terms [where n is even].
n=int(input("Enter an even number of terms: "))

for i in range(-n,n+1,3):
    print(i,end=" ")

print()
