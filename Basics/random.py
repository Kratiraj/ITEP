n= int(input())

# count =0
temp=n
sum=0

for i in range(1,n//2+1):
    if n%i==0:
        sum = sum+i

print(sum,temp)


# while n>0:
#     count+=1
#     n=n//10

# n=temp

# while n>0:
#     x=n%10
#     sum = sum + x**count
#     n = n//10


# print(temp,sum)

# print(count)

print("--"*90)
# number = int(input("Enter Number : "))

# i=1

# while(i<=number):
#     print(i)
#     i=i+1


# n=5
# i=1
# sum = 0
# while(i<=n):
#     sum = sum+i
#     i=i+1
# print(sum)

# fact =1
# while(number>0):
#     fact = number*fact
#     number-=1

# # print(fact)
# i=1
# while (i<=number):
#     if (number%i==0):
#         print(i)
#     i+=1

# n = int(input("Enter number of terms: "))

# a = 0
# b = 1
# i = 1

# while i <= n:
#     print(a, end=" ")
    
#     c = a + b
#     a = b
#     b = c
    
#     i = i + 1

# while (n>0):
#     print(n, end=" ")
#     n=n-1
i = 1
num = -6

# while i <= 90:
#     print(chr(i), end=" ")
#     i += 1
# while(i<=n):
#     print(num)

#     num+=3
#     i+=1
n = int(input("Enter N: "))

# i = 1
# num = 1
# diff = 1

# while i <= n:
#     print(num, end=" ")
#     num += diff
#     diff += 1
#     i += 1

# i=0
# while i<=n:
#     print(i*7,end=" ")

#     i+=1

i=1
while i<=n:
    if(i%2!=0):
        print(i**3)

    i+=1