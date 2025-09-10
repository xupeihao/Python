'''
元组的定义用（）
元组的元素用逗号隔开
元组是一种不可变的序列
防止元组的元素被修改
'''
name = ("张三","李四","王五","赵六")
print(name)
print(name[0])

#name[0] = "小行星"
#print(name)

name_list = "STC8","GD32"
print(name_list)  

def func():
    #如果返回多个参数自动打包成元组
    return "STC8" , "GD32"

ret = func()
print(ret)

#元组的解包
a,b = ("STC8","GD32")
print(a)
print(b)


#交换数据
a = 10
b = 20
a,b = b,a#利用元组的解包交换数据
print(a)
print(b)

#获奖名单
name_list = ["张三","李四","王五","赵六"]   
#确定后转为元组
name_tuple = tuple(name_list)
print(name_tuple)

