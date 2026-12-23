# Q19) 1 + 1/2 + 1/3 + ... n terms (find sum).
n=int(input("Enter N: "))
total=0
for i in range(1,n+1):
    total=total+1/i
print("Sum =",total)
