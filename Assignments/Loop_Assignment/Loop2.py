# n = int(input("Enter a number: "))
# reverse = 0

# for i in range(len(str(n))):
#     digit = n % 10
#     reverse = reverse * 10 + digit
#     n = n // 10


# while (n>0):
#     reverse = reverse*10 + n%10
#     n=n//10

# print("Reverse =", reverse)

# x=int(input())
# y=int(input())

# for i in range(y):
#     x=x*y

# # print(x)
n=int(input())
sum=0

i=1
while (i<n):
    if(n%i==0):
        sum = sum+i
    i=i+1
print(sum)
# count = 0
# while n>0:
#     # sum = sum+n%10
#     n=n//10
#     count+=1
# print(sum,count)



# count=0
# while n>0:
#     count = count+1
#     n = n//10

# n=n
# while n>0:
#     x=n%10

#     sum=sum+x**count
#     n=n//10

# print(sum)

