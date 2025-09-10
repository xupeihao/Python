'''
led
ws2812

定义一个灯
    抽取属性
        status:开关
    抽取行为
        亮
        灭
'''

class LEDBase:
    def __init__(self,status):
        self.status = status
    def on(self):
        self.status = True
    def off(self):
        self.status = False

class ColorLED(LEDBase):
    def __init__(self,status,color):
        super().__init__(status)
        self.color = color
    def __str__(self):
        return f'我是{self.color}的灯'
class WS2812(ColorLED):
    def __init__(self,status,color):
        super().__init__(status,color)
    def change_color(self,color):
        self.color = color
        
    def __str__(self):
        return f'我是ws2812{self.color}的灯,我现在是{self.status}'
common_led = ColorLED(False,'红色')
print(common_led)
ws2812_led = WS2812(False,'红色')
ws2812_led.on()
print(ws2812_led)
