name_list = ["张三","李四","王五","赵六"]
#增加
name_list.append("王二")#在列表的末尾添加一个元素
print(name_list)
#删除
name_list.remove("张三")
print(name_list)

name_list.pop()#删除最后一个元素
print(name_list)
name_list.pop(0)#删除指定索引的元素
print(name_list)

name_list[0] = "小行星"
print(name_list)

