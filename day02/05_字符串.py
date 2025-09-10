str1 = 'hello world'
str2 = "双引号字符串"
str3 = """
三引号字符串
可以换行
"""
#打印
print(str1,type(str1))
print(str2,type(str2))
print(str3,type(str3))

#字符串的遍历
print(str1[0])

for ch in str1:
    print(ch)
    
a = "abc123"
print(a.isalpha())
a = "123"
print(a.isdigit())
a = "abc"
print(a.isalpha())



print("*********************************************************")
#   0 1 2 3 4
d = "我爱北京天安门"
d.find("北京")
print(d.find("北京"))#起始索引
print(d.find("上海"))#没有找到返回-1
d = "我爱北京天安门天王盖地虎我爱北京天安门"
print(d.rfind("北京"))#从右往左查找

print(d.replace("天安门","黑马程序员"))
print(d)
d=d.replace("天安门","黑马程序员")
print(d)


print("************************字符串的切割*********************************")
data = "192.168.1.1"
print(data.split("."))
print("************************字符串的空白*********************************")
data = "  121  "
print(data.strip())
print(data.lstrip())
print(data.rstrip())
