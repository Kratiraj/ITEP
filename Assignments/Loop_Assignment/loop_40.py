# Q40) WAP to count no. of even and odd digits in a number.
n=int(input("Enter number: "))
if n<0:
    n=-n
even_count=0
odd_count=0
if n==0:
    even_count=1
else:
    while n>0:
        digit=n%10
        if digit%2==0:
            even_count=even_count+1
        else:
            odd_count=odd_count+1
        n=n//10
print("Even digits =",even_count)
print("Odd digits =",odd_count)
