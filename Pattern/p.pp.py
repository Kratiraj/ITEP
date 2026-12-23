# 1
# 01
# 101
# 0101
# 10101

# no = int(input("Enter N : "))

# for i in range(1,no):
#     for j in range(i):
#         if i % 2 == 0:
#             print(f"1" * (1 + i) )
#         else:
#             print(f"0 1"*(j + 1))
#     print()

# no = int(input("Enter N : "))

# for i in range(1, no):
#     for j in range(i):
#         if (i + j) % 2 == 1:
#             print("1", end="")
#         else:
#             print("0", end="")
#     print()


# q--2
# 1
# 23
# 456
# 78910

# no = int(input("Enter no: "))
# num = 1
# for i in range(1,no+1):
#     for j in range(1,i):
#         print(num,end="")
#         num += 1
        
#     print()

# q--3
# 5
# 54
# 543
# 5432
# 54321

# for i in range(5,0,-1):
#     for j in range(5,i-1,-1):
#         print(j,end="")
#     print()

# q--4
# 1
# 10
# 1 1
# 1  0
# 10101

# for i in range(1,7):
#     for j in range(i):
#        if (i == 3 and j == 1) or i == 4 and (j == 1 or j == 2):
#            print(" ",end="")
#        elif j % 2 == 0:
#            print("1",end="")
#        else:
#            print("0",end="")
#     print()
           
# 1
# 10
# 101
# 1010
# 10101

no = int(input("Enter N : "))

for i in range(1, no):
    for j in range(1,no-i):
        print(" ",end="")
    for k in range(i):
        if  j % 2 == 0:
            print("1", end="")
        else:
            print("0", end="")
    print()


# 1
# 12
# 123
# 1234
# 123
# 12
# 1

for i in range(1,6):
    for j in range(1,6-i):
        print(" ",end="")
    for k in range(1,i):
        print(k,end="")
    print()
temp=1
for l in range(1,5):
    
    for i in range(1,temp+1):
        print("",end=" ")

    for m in range(1,5-l):
        print(m,end="")
    print()
    temp+=1

# 1
# 212
# 32123
# 43212346
# 543212345

# for i in range(1,6):
#     for space in range(6,i,-1):
#         print(" ",end="")
#     for j in range(i,1,-1):
#         print(j,end="")
#     for j in range(1,i+1):
#         print(j,end="")
#     print()


for i in range(1,6):
    for j in range(1,i +1):
        if i > j and i!= 5 and j != 1:

            print("@",end="")
        else:
            print("*",end="")

    print()

for i in range(1,6):
    for j in range(1,6):
        if i == j or i + j == 7:
            print("*",end="")
        else:
            print(" ",end="")
    print()
# 1
# 10
# 101
# 1010
# 10101

# no = int(input("enter no :"))
# for i in range(no):
#     for j in range(i):
#         if j % 2 == 0:
#             print("1",end="")
#         else:
#             print("0",end="")
#     print()

# q--2
# 1
# 123
# 12345
# 1234567
# 123456789

# for i in range(1,9,2):
#     for j in range(1,i+1):
        
#         print(j,end="")
#     print()

# q--3
# 12345
# 1234
# 123
# 12
# 1

# for i in range(6,1,-1):
#     for j in range(1,i+1):
#         print(j,end="")
#     print()

# for i in range(6,1,-1):
#     for j in range(1,i):
#         print(i,end="")
#     print()


# q--4
# 1
# 123
# 12345
# 1234567
# 123456789

# no = int(input("Enter no :"))
# for i in range(1,no + 1):
#     for j in range(1,i + 1):
#         print(i,end="")
#     print()

# q--5
# 123456
# 54321
# 1234
# 321
# 12
# 1

# for i in range(6,0,-1):
#     if i % 2 == 0:
#         for j in range(1,i+1):
        
#             print(j,end="")
#     else:
#         for k in range(i,0,-1):
#             print(k,end="")
#     print()


# # 1
# #     2
# #     3
# #     4
# # 123454321
# #     4
# #     3
# #     2
# #     1
# n = int(input("Enter n:"))
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if i == n //2+1:
#             print(j,end=" ")
#         elif j== n//2+1:
#             print(i,end=" ")
#         else:
#             print(" ",end=" ")
#     print()

#     1               
#    101            
#   10101         
#  1010101           
#  101010101
# 10101010101

n = 6 


for i in range(n):
    
    for j in range(n - i - 1):
        print(" ", end="")

    for k in range(2 * i + 1):
        if k % 2 == 0:
            print("1", end="")
        else:
            print("0", end="")

    print()

# 1
# 12
# 1 3
# 1  4
# 12345

# n = int(input("Enter n :"))
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         if (i == 3 and j == 2) or (i == 4 and j == 3)or (i==4 and j==2):
#             print(" ",end="")
#         else:
#             print(j,end="")
#     print()

# q--2
# 1
# 222
# 33333
# 4444444
# 555555555

# no = int(input("Enter no :"))
# for i in range(1,no+1):
#     for j in range(1, 2*i):
#         print(i,end="")
#     print()

# q--3
# 1
# 12
# 123
# 1234
# 12345

# n = int(input("Enter n :"))
# for i in range(1,n):
#     for j in range(1,n-i):
#         print(" ",end="")
#     for j in range(1,i+1):
#         print(j,end="")
#     print()

# 1
# 22
# 333
# 4444
# 55555

# n = int(input("Enter n :"))
# for i in range(1,n):
#     for j in range(1,n-i):
#         print(" ",end="")
#     for j in range(1,i+1):
#         print(i,end="")
#     print()

# 1
#     2
#     3
#     4
# 123454321
#     4
#     3
#     2
#     1

c =10
for i in range(1,10):
    for j in range(1,10):
        if i == 10//2 and j <=5:
            print(j,end="")
        elif j == 10// 2 and i<5:
            print(i,end="")
        elif i == 10//2 and j > 5:
            print(10-j,end="")
        elif j == 10// 2 and i > 5:
            print(10-i,end="")
      
        else:
            print(" ",end="")
    print()