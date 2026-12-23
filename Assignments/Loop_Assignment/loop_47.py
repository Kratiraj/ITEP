# Q47) WAP to print tables of all the numbers between two entered numbers.
start=int(input("Enter starting number: "))
end=int(input("Enter ending number: "))

for num in range(start,end+1):
    print("Table of",num)
    for i in range(1,11):
        print(f"{num} X {i} = {num*i}")
    print()
