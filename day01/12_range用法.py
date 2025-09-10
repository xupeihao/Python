arr = range(0,10)
print(arr,type(arr))
print(arr[0],arr[1])
print(list(arr)) #[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

#如果起始值为0可以省略
arr = range(10)
print(list(arr)) #[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]


arr = range(1,10,2)
print(list(arr)) #[1, 3, 5, 7, 9]

arr = range(1,10,3)
print(list(arr)) #[1, 4, 7]

arr = range(10,0,-1)
print(list(arr)) #[10, 9, 8, 7, 6, 5, 4, 3, 2, 1]

for i in arr:
    print(i)
    
for i in range(10):
    print(i)
