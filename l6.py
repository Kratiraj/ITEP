# arr = [1,2,6,5,4]
# val = int(input("Value is : "))
# rem=[]

# for i in range(len(arr)):
#     if arr[i]!=val:
#         rem.append(arr[i])

# print(rem)

arr = [1,5,3,2,5]
val = int(input("Value is : "))
pos=0
for i in range(len(arr)):
    if arr[i]!=val:
       arr[pos]=arr[i]
       pos+=1

arr=arr[:pos]
print(arr)
# res={}
# for i in arr:
#     res[i]=1

# print(res)