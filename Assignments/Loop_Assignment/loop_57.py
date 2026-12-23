# Q57) WAP to print all the prime numbers between two entered numbers.
start=int(input("Enter starting number: "))
end=int(input("Enter ending number: "))

for num in range(start,end+1):
    if num>=2:
        count=0
        for i in range(1,num+1):
            if num%i==0:
                count=count+1
        if count==2:
            print(num,end=" ")
print()
