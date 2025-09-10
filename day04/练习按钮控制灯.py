import sys
import os
from PyQt5.QtWidgets import *
import serial


ser = serial.Serial('COM17',115200)
print(ser.is_open)

open_cmd = [0x01]
close_cmd =[0x32]
# 给按钮添加单击事件
def btn_openclick():
    print("开灯")
    ser.write(open_cmd)
# 给按钮添加单击事件
def btn_closeclick():
    print("关灯")
    ser.write(close_cmd)

# 1. 创建QT应用程序
app = QApplication(sys.argv)

# 2. 创建一个显示对象
window = QWidget()

# 窗口的大小和位置（更合理的尺寸）
window.setGeometry(300, 100, 800, 600)

# 窗口的标题
window.setWindowTitle("我在黑马学习嵌入式")

# 创建按钮并设置文本
btn = QPushButton("开灯", window)  # 直接在构造函数中设置文本

# 给按钮添加单击事件
def btn_openclick():
    print("开灯")
    ser.write(open_cmd)
    
btn.clicked.connect(btn_openclick)

# 创建按钮并设置文本
btn_close = QPushButton("关灯", window)  # 直接在构造函数中设置文本

# 给按钮添加单击事件
def btn_closeclick():
    print("关灯")
    ser.write(close_cmd)
    
btn_close.clicked.connect(btn_closeclick)
btn_close.move(100,0)
# 3. 将窗口显示出来
window.show()

# 4. 让程序始终运行
sys.exit(app.exec())
