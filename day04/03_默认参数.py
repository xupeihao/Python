
def say_hello1(name):
    print('你好1',name)
say_hello1('王五')
# say_hello1()  #报错
# TypeError: say_hello1() missing 1 required positional argument: 'name'


def say_hallow2(name='张三'):
    print('你好',name)
    
say_hallow2()
# 没有参数启动默认参数
say_hallow2('李四')
# 有参数不启动默认参数


# def say_hello3(name='张三',age):
# SyntaxError: non-default argument follows default argument
# 若函数带有默认参数，默认参数只能跟在默认参数后面
def say_hello3(age,name='张三'):
    print('你好3',age,name)
    
say_hello3(18,'王五')
say_hello3(18)


def say_hellow4(name,age,score):
    print('姓名:%s,年龄:%d,成绩:%d'%(name,age,score))
    print(f'姓名:{name},年龄:{age},成绩:{score}')
say_hellow4('张三',18,90)
say_hellow4(name='李四',age=18, score=90)
# 可改变传参顺序，见名知意

