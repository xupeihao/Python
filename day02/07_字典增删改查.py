stu_dict = {'name': '张三', 'age': 18, 'sex': '男'}
print(stu_dict,type(stu_dict))

#增
stu_dict['height'] = 1.8
print(stu_dict)

stu_dict["hobby"] = "篮球"
print(stu_dict)

#删
del stu_dict["hobby"]
print(stu_dict)

#改
stu_dict["age"] = 20
print(stu_dict)

#查
print(stu_dict["name"])
print(stu_dict.get("name"))

for d in stu_dict:
    print(d,stu_dict[d])
    
    
print("*"*20)

for key in stu_dict.keys():
    print(key)
    
for value in stu_dict.values():
    print(value)
