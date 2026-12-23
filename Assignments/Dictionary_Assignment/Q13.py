# 13. Check whether a dictionary is empty.


a={}
flag=False
for key in a.keys():
    if  key:
        flag=True
if flag:
    print("Dictionary is not empty")
else:
    print("Dictionary is  empty")