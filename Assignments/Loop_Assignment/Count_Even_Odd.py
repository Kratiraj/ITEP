# Check count of even and odd number in a digit


n=int(input("Enter value : "))

even = 0
odd=0

while n>0:
    x=n%10

    if x%2==0:
        even += 1
    else :
        odd += 1

    n = n//10

print(f"count of even : {even}\ncount of odd : {odd}")