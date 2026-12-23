import sys

# These is my code of list
l1 = [10,20,30,40]

print(f'len : {len(l1)}')

# size = sys.getsizeof(l1)
l1.append(100)

print(l1)

size = sys.getsizeof(l1)



l2 = [10,20,30,40,50,60,70,80,90,100]
print(l2[2:9:2])

print(size)

l2.insert(50,700)
print(l2)


l2.extend([5,2,3])
print(l2)

l2[2:8:2] = ['a','b','c']
print(l2)

l2.remove('a')
print(l2)

l2.pop(9)
print(l2)

l2.clear()
print(l2)