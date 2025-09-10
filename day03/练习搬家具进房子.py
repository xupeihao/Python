class Item:
    def __init__(self,name,area):
        self.name = name
        self.area = area
    def __str__(self):
        return f'名称：{self.name}，面积：{self.area}'
    
class House:
    def __init__(self,address,area):
        self.address = address
        self.area = area
        self.free_area = area
        self.items = []
    def __str__(self):
        return f'地址：{self.address}，面积：{self.area}，剩余面积：{self.free_area}，家具：{[item.name for item in self.items]}'
    def add_item(self,item):
        if self.free_area >= item.area:
            self.items.append(item)
            self.free_area -= item.area
        else:
            print('家具太大了，不能搬入')
            
黑马413 = House('黑马413',100)
table  = Item('桌子',20)
chair  = Item('椅子',10)
heater = Item('暖气',10)
黑马413.add_item(table)
黑马413.add_item(chair)
黑马413.add_item(heater)

print(黑马413)
