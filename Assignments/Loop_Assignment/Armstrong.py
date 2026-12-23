# Check the number is Armstrong or Not

n = int(input("Number is :"))

temp = n
count = 0

sum = 0

while n!=0:
    count += 1
    n //= 10

n = temp

while n!=0:
    x = n%10
    sum = sum + x**count
    n //= 10

print(f"Sum is : {sum}")

if temp == sum:
    print(f"{temp} is Armstrong")

else:
    print(f"{temp} is Not Armstrong")