class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age


class Father(Person):
    def __init__(self,name,age):
        super().__init__(name,age)
        self.money = 10000
    def chouyan(self):
        print(f'我是{self.name}的抽烟')
    def hejiu(self):
        print(f'我是{self.name}的喝酒')   
class Mother(Person):
    def __init__(self,name,age):
        super().__init__(name,age)
        self.money = 10000
    def xiyi(self):
        print(f'我是{self.name}洗衣')
    def zuofan(self):
        print(f'我是{self.name}做饭')  
        
class Son(Motheer,Father):
    def __init__(self,name,age):
        super().__init__(name,age)
        self.money = 10000
    def chouyan(self):
        print(f'我是{self.name}的抽烟')
    def hejiu(self):
        print(f'我是{self.name}的喝酒')
    def xiyi(self):
        print(f'我是{self.name}洗衣')
    def zuofan(self):
        print(f'我是{self.name}做饭')  
老张 = Father('老张',50)
老张.chouyan()       
老张.hejiu()