class 父亲:
    def __init__(self,name,age):
        self.name = name
        self.age = age
        self.money = 1000000
    def __str__(self):
        return f'我是{self.name},我今年{self.age}岁,我有{self.money}元'
# 定义一个子类:class 子类名(父类名):
class 儿子(父亲):
    def __init__(self,name,age):
        # 调用父类的初始化方法
        super().__init__(name,age)
        self.score = 100
        
老张 = 父亲('老张',50)
print(老张)

#创建儿子对象
张三 = 儿子('张三',18)
print(张三.name)
print(张三.age)
print(张三.money)
print(张三.score)
print(张三)

张三.money = 1000
print(张三)

print(老张)