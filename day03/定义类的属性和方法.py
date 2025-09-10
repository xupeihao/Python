'''
定义类的属性和方法
    class 类名:
        属性：静态特征，姓名，年龄
        方法：动态行为，eat,run,coding
    init方法：
        1.初始化方法，构造对象时自动调用
        2.定义属性
'''

class 讲师:
    def __init__(self,name,age):
        print('类的初始被调用了',self)#初始化方法
        #给对象添加属性
        self.姓名 = name
        self.年龄 = age
肖老师 = 讲师('肖ss',18)
print(肖老师.姓名,肖老师.年龄)
李老师 = 讲师('李ss',19)
print(李老师.姓名,李老师.年龄)
