# Python多重继承机制说明
# 在Python中，当一个类继承多个父类时，属性和方法的继承遵循以下规则：
# 1. 属性：当使用super()调用初始化方法时，只会调用第一个父类(按照继承列表顺序)的__init__方法
# 2. 方法：所有父类的方法都可以被继承和访问

class Mother():
    def __init__(self,name,age,sex):
        self.name = name
        self.age = age
        self.sex = sex
    def wash(self):
        print('我会洗衣服')
class Father():
    def __init__(self,name,age,sex):
        self.name = name
        self.age = age
        self.sex = sex
    def smoke(self):
        print('我会抽烟')

class Son(Mother,Father):
    def __init__(self,name,age,sex):
        # super()会调用第一个父类(Mother)的__init__方法
        # 所以Son对象的属性(name, age, sex)来自Mother类
        super().__init__(name,age,sex)

# 创建Son类的实例
张三 = Son('张三',18,'男')
# 可以调用Father类的smoke方法
张三.smoke()
# 可以调用Mother类的wash方法
张三.wash()
# 访问继承自Mother类的属性
print(张三.name)
print(张三.age)
print(张三.sex)

print('* '* 50)

# 单继承示例
class Person():
    def __init__(self,name,age):
        self.name = name
        self.age = age
class Father(Person):
    def __init__(self,name,age):
        super().__init__(name,age)

# 回答你的问题：
# 是的，在多重继承中，当使用super()时，会从第一个父类继承属性，
# 但可以从所有父类中继承和访问方法。
# 这是因为Python使用了"方法解析顺序"(MRO)来决定属性和方法的查找顺序。
        
