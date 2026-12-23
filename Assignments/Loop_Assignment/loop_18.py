# Q18) 1 2 2 4 8 32 ... n terms.
n=int(input("Enter number of terms: "))
if n>=1:
    a=1
    print(a,end=" ")
if n>=2:
    b=2
    print(b,end=" ")
for i in range(3,n+1):
    c=a*b
    print(c,end=" ")
    a=b
    b=c
print()
