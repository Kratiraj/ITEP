# Q39) WAP to check whether entered number is strong or not.
n=int(input("Enter number: "))
original=n
if n<0:
    print("Not a strong number")
else:
    temp=n
    total=0
    if temp==0:
        total=1
    else:
        while temp>0:
            digit=temp%10
            factorial=1
            for i in range(1,digit+1):
                factorial=factorial*i
            total=total+factorial
            temp=temp//10
    if total==original:
        print("Strong number")
    else:
        print("Not a strong number")
