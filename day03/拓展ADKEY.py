"""
GPIO -- IOKEY
        轮询读取按键状态
        按键按下，执行逻辑
ADC  -- ADKEY
        轮询读取按键状态
        按键按下，执行逻辑
拓展ADKEY
"""

import time


UPLOAD_R = 22
ADC_KEY1 = 4096 *(0/ (0 + UPLOAD_R))
ADC_KEY2 = 4096 *(13/ (13 + UPLOAD_R))
ADC_KEY3 = 4096 *(62/ (62 + UPLOAD_R))

ADC1 = (ADC_KEY1 + ADC_KEY2)/2
ADC2 = (ADC_KEY2 + ADC_KEY3)/2
ADC3 = (ADC_KEY3 + 4096)/2
class KEY:
    def __init__(self, pin,state):
        self.pin = pin
        self.state = state
    def key_scan(self):
            print("按键扫描")
class ADKEY(KEY):
    def __init__(self, pin,state):
        super().__init__(pin,state)
    #ADC按键判断阈值列表
    self.adc_value = [ADC1,ADC2,ADC3]
    def key_scan(self):
        
        while True:
            print("ADC按键扫描")
            count_adc = 1000
            for count_adc in self.adc_value:
                if count_adc < count_adc:
                    count_adc = count_adc
    