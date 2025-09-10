# *args必须写在末尾
def add(*args):
    print(args,type(args))
    
add(1)
add(1,2)
add(1,2,3)
tuple1 = (1,2,3)
add(*tuple1)
# 解包元组，将元组中的元素一个一个的传递给函数
tuple2 = (1,2,3,4,5)
add(tuple2)

# 字典参数
def print_info(**kwargs):
    print(kwargs,type(kwargs))
    for key,value in kwargs.items():
        print(key,value)
print_info(name='张三',age=18,score=90)


def demo(*args,**kwargs):
    print(args)
    print(kwargs)
demo(1,2,3,name='张三',age=18,score=90)