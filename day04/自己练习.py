def div(a,b):
    try:
        c = a / b
        print(c)
    except Exception as e:
        print(e)
    else:
        print('没有异常')
    finally:
        print('finally')
div(1,2)
div(2,0)

def add(*args):
    print(args)
add(1,2,3)

def add(**kwargs):
    print(kwargs)
add(name='张三',age=18,score=90)
def demo(*args,**kwargs):
    print(args)
    print(kwargs)
demo(1,2,3,name='张三',age=18,score=90)
def demo2(*args,**kwargs):
    print(args)
    print(kwargs)
demo2(1,2,3,name='张三',age=18,score=90)

f = open('abc.txt','r')
data = f.read()
print(data)
f.close()

with open('abc.txt','r') as f:
    data = f.read()
    print(data)
