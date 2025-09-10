filename = input("请输入文件名")
# b.py
# 新文件名是输入的文件名加[复制]加后缀
ret = filename.split('.')
name = ret[0]
ext = ret[1]
new_name = name + '[复制].' + ext
print(new_name)
# 只读打开要备份的文件
# 写入的方式打开复制到的文件
with open(filename,'r',encoding='utf-8') as f1:
    with open(new_name,'w',encoding='utf-8') as f2:
        for line in f1:
            f2.write(line)
print('备份完成')
