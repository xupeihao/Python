'''
信号: 按钮单击 pyqtSignal()
槽  : 回调函数，信号触发后自动调用的函数，@pyqtsigneal装饰器
信号和槽的连接: 信号.connect(槽)
发射信号: 信号.emit()
'''
from PyQt5.QtWidgets import *
from PyQt5.QtCore import pyqtSignal, QObject, pyqtSlot

class MyObject(QObject):
    # 定义一个信号
    my_signal = pyqtSignal(str, int)
    # 定义一个槽
    @pyqtSlot(str, int)
    def my_slot(self, msg, num):
        print(msg*num)
        
obj = MyObject()
# 信号和槽的连接
obj.my_signal.connect(obj.my_slot)
# 发射信号
obj.my_signal.emit('hello', 100)
