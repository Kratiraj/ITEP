l = [5,4,6,2,4,9,8,7,4]

target = int(input("Enetr Target : "))

a=[]
for i in range(len(l)):
    if l[i]==target:
        a.append(i)


if len(a)!=0:
    s="Element found"
    for element in a:
        s = s + " "+str(element)
    print(s)

else:
    print("Element NOt found")
