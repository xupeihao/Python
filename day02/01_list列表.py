'''
列表用[]定义,元素之间用逗号,分隔
'''
arr = [1,2,3,4,5]
print(arr)
print(arr[0])
for a in arr:
    print(a)
print('*'*20)

print(len(arr))#列表的长度
print(max(arr))#列表的最大值
print(min(arr))#列表的最小值
print(sum(arr))#列表的和

arr2 = [4,5,6,7,8,9]

print(arr+arr2)#列表的拼接
print(arr*2)#列表的重复

arr3 = [1,"hello",3.14,True]
print(arr3 + arr2)#列表的拼接
print(arr3*2)#列表的重复


