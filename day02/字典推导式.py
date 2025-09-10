'''
字典推导式
字典推导式的格式：{key:value for循环 if判断}
'''
dict1 = {k2:v2 for k2,v2 in zip(range(1,10),range(100,110))}
print(dict1)

for key,value in zip(range(1,10),range(100,110)):
    print(key,value)

