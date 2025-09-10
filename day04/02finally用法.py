f = None
try:
    #打开某种资源，占用了某种端口
    f = open('test.txt','w')
    a = 10 /0
    f.write('hello worlf')
except Exception as e:
    print(e)
finally:
    # 不管有没有异常都应该释放资源
    f.close()
    
    
try:
    for i in range(10,0,-1):
        print(10/i)
        
except Exception as e:
    print(e)
else:
    print('没有异常')
finally:
    print('finally')
