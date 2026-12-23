# CHeck the number is palindrome or not


n = int(input("Enter number : "))

reverse = 0
temp =n

while n!=0:
    x = n%10
    reverse = reverse * 10 + x
    n = n//10

print(f"Reverse Number : {reverse}")

if temp == reverse:
    print(f" palindrome number ")

else :
    print(f"Not palindrome")

    