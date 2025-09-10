'''
多态指的是一类事物有多种形态（一个类有多个子类）
多态的概念依赖于继承
'''

class Human:
    def __init__(self,role):
        self.role = role
    def sleep(self):
        print('我会睡觉')
    def run(self):
        print('我会跑')
class ZH_Human(Human):
    def __init__(self):
        super().__init__("中国人")
    def eat(self):
        print('我会用筷子吃')
class US_Haman(Human):
    def __init__(self):
        super().__init__("美国人")
    def eat(self):
        print('我会用刀叉吃')
class AF_Haman(Human):
    def __init__(self):
        super().__init__("非洲人")
    def eat(self):
        print('我会用手吃')
class ID_Haman(Human):
    def __init__(self):
        super().__init__("印尼人")
    def eat(self):
        print('我会用脚吃')
zh_man = ZH_Human()
us_man = US_Haman()
af_man = AF_Haman()
id_man = ID_Haman()

def someone_eat(someone):
    someone.eat()
someone_eat(zh_man)
someone_eat(us_man)
someone_eat(af_man)
someone_eat(id_man)
