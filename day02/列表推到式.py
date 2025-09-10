'''
列表推到式
列表推导式的格式：[计算公式 for循环 if判断]
'''
# 需求：将1-10的奇数数字平方后添加到列表中
data = []
for i in range(1,11):
    if i % 2 == 1:
        data.append(i**2)
print(data)

data2 = [i**2 for i in range(1,11) if i % 2 == 1]
print(data2)
