a = "hallow"
print(a*3)

a = 10
b =3 
print(a/b)
print(a%3)
print(a**2)
print(a**3)


a = "abc"
b = 123
# TypeError: can only concatenate str (not "int") to str
#需要将int强转为字符串
b = str(b)
print(a+b)

#覆盖了系统内部关键字
'''
str = 123
print(a+str)
'''

print('='*10)