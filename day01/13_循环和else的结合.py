for i in range(10):

    print(i)
else:             #没有发生break,可以用于检查循环是否正常退出
    print("循环正常结束")   
    
for i in range(10):

    print(i)
    if i == 5:
        break
else:
    print("循环正常结束")
    