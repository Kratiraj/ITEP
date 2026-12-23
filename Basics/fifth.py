# Bitwise Operators

x=11 & 9
y=11 | 9


print(x,y)

z = int(input("The number is : "))

n = z&1

print(n)

# Swapping two number without third variable 
a=int(input("Value of a : "))
b=int(input("Value of b : "))
print(a,b ,'\n', b,a)

# Swapping two number using bitwise operator 

a = a^b
b= a^b
a= a^b

print(f" After Swaping = {a,b}")

c = 20<<3
d=20>>3
e = ~20

print(c,'\n',d,'\n',e)