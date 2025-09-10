class person:
    def __init__(self,name,age):
        # 内置函数
        self.name = name
        self.age = age
        self.__sex = '男'
        self.__money = 0
    def say_money(self):
        # 普通函数
        print(f'我是{self.name},我有{10000}元,自己知道只有{self.__money}元')
    def __穿裙子上学(self):
        # 私有函数
        # 函数私有化
        print('我是张三,我穿裙子上学')
    def __抽烟(self):
        print('我是张三,我抽烟')
zhangsan = person('张三',18)
print(zhangsan.name)
print(zhangsan.age)
# print(zhangsan.__sex)
# print(zhangsan.__money)
zhangsan.say_money()
# # AttributeError: 'person' object has no attribute '__穿裙子上学'
# zhangsan.__穿裙子上学()
# # AttributeError: 'person' object has no attribute '__抽烟'
# zhangsan.__抽烟()

