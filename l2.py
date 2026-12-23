l2 = [2,5,7,19,20,24,55]
sum=0
for i in l2:
    sum = sum+i

print(sum)

even =0
odd=0

for j in l2:
    if j%2==0:
        even = even+j
    else:
        odd = odd+j


print(f"Sum of even {even} \nSum of Odd {odd}")