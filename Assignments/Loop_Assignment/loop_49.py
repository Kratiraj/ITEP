# Q49) WAP to find out all the perfect numbers between two entered numbers.
start=int(input("Enter starting number: "))
end=int(input("Enter ending number: "))

for num in range(start,end+1):
        total=0
        for i in range(1,num):
            if num%i==0:
                total=total+i
        if total==num:
            print(num,end=" ")
print()
