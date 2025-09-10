'''
使用with关键字打开文件
可以省略关闭文件的操作
可以让代码更加简洁
也可以避免忘记关闭文件的情况
'''

with open('abc.txt','r') as f:
    data = f.read()
    print(data)
    
print(f.closed)