'''
set集合,无序，且元素唯一
'''
name_list = {"张三", "李四", "王五", "张三"}
print(name_list)

# 增
name_list.add("赵六")
print(name_list)

# 删
name_list.remove("张三")
print(name_list)

name_list.pop()
print(name_list)
#改
name_list.update({"张三","王五"})
print(name_list)

#查
"张三" in name_list
print("张三" in name_list)