#  Merge two dictionaries. If a key exists in both dictionaries, use the
#  value from the second dictionary.


a = {1: 2, 2: 3, 3: 1}
b= {2:4,4:5,6:7}


for key,value in b.items():
    a[key]=value
print(a)