'''
取一个str、list、tuple的部分元素是非常常见的操作
● 切片 译自英文单词slice,指的是一部分
● 切片 根据 步长step 从原序列中取出一部分元素组成新序列
● 切片适用于 字符串、列表、元组

容器[角标]:从容器中取出指定元素
容器[开始:结束:步长]:从开始角标开始
'''

data = "中华人民共和国万岁"
print(data[0])
print(data[1])
print(data[2])
print(data[3])
print(data[4])
print(data[5])
print(data[6])
print(data[7])
print(data[8])


print(data[4:7:1])

print(data[1:3:1])
#如果步长为1,可以省略
print(data[1:3])
print(data[1:3:])

#如果起始为0,可以省略
print(data[0:3])
print(data[:3])

print(data[1:])

print(data[:])

#步长为负数,表示从后往前取
print(data[::-1])

print("*"*30)

