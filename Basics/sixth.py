n = int(input("number is : "))

if (n&1) == 0:
    print("even")
else :
    print("odd")

print(f"{n} is even ") if(n&1)==0 else print(f"{n} is odd")