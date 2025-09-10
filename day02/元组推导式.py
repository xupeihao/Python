'''
元组推导式
元组推导式的格式：(计算公式 for循环 if判断)
注意：在Python中，元组推导式实际上返回的是一个生成器对象，
需要使用tuple()函数将其转换为实际的元组。
'''

# 创建一个生成器对象
data1 = (i for i in range(1,11))
print("生成器对象:", data1)  # 输出：<generator object <genexpr> at 内存地址>

# 将生成器对象转换为元组
data2 = tuple(i for i in range(1,11))
print("转换后的元组:", data2)

# 带条件判断的元组推导式
data3 = tuple(i for i in range(1,11) if i % 2 == 0)
print("偶数元组:", data3)

# 也可以先创建生成器对象，再转换为元组
gen = (i*2 for i in range(1,6))
data4 = tuple(gen)
print("双倍数值元组:", data4)

