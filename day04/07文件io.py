# FileNotFoundError: [Errno 2] No such file or directory: 'abc.txt'
# 默认的模式是只读权限
# 打开文件
f = open('abc.txt','w+')
f.write('hello world')
# io.UnsupportedOperation: not readable
data = f.read()
print(data)
# 关闭文件
f.close()
