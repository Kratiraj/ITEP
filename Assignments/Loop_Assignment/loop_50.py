# Q50) WAP to find out all the palindrome numbers between two entered numbers.
start=int(input("Enter starting number: "))
end=int(input("Enter ending number: "))

for num in range(start,end+1):
        temp=num
        reverse=0
        while temp>0:
            reverse=reverse*10+temp%10
            temp=temp//10
        if reverse==num:
            print(num,end=" ")
print()
