'''
def 函数名():
    函数体
'''
#不带参数的函数
def say_hello():
    print("hello world")
    print("123")
    print("456")

print("789")
say_hello()

#带参数的函数
def say(name):
    '''
    这是一个打招呼的函数
    :param name: 姓名
    :return: 无
    '''
    print("say:",name)
say("张三") 
say(123)

#多个参数的函数
def add(a,b):
    '''
    这是一个加法函数
    :param a: 第一个参数
    :param b: 第二个参数
    :return: 两个参数的和
    '''
    print("a+b=",a+b)
add(1,2)

def max(a,b):
    '''
    这是一个求最大值的函数
    :param a: 第一个参数
    :param b: 第二个参数
    :return: 最大值
    '''
    if a>b:
        return a
    else:
        return b
print(max(10,20))

#函数返回多个值
def div(a,b):
    '''
    这是一个除法函数
    :param a: 第一个参数
    :param b: 第二个参数
    :return: 商,余数,商
    '''
    return a//b,a%b,a/b

print(div(10,3))
