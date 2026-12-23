
target = int(input("Enter target Value : "))
l = [1,2,3,4,5,6,7]
for i in range(len(l)):
    if l[i]==target:
        print(f"Element found at :{i}")
        break
    
else:
    print("Element not found")




