n = int(input("number will be : "))

for i  in range(1,n+1):
    for j in range(1,i+1):
        print("*" , end=" ")
    print()

print("-"*50)

for i  in range(1,n+1):
    for j in range(1,n+1):
        print("*" , end=" ")
    print()

print("-"*50)

for i  in range(1,n+1):
    for j in range(i,n+1):
        print("*" , end=" ")

    print()

print("-"*50)


for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end=" ")

    for k in range(1,i+1):
        print("*",end=" ")
    print()
