from PyQt5.QtWidgets import *

# 插件一个应用程序
app = QApplication([])
# 创建一个显示窗口
window = QWidget()
window.setWindowTitle('显示按钮')

# 创建一个按钮
btn = QPushButton('按钮')

# 把按钮添加到窗口
btn.setParent(window)

# 给按钮添加点击事件
def btn_click():
    print('按钮被点击了')

# 把按钮的点击事件和函数关联起来
btn.clicked.connect(btn_click)

# 把窗口显示出来
window.show()

# 让qt程序一直运行
app.exec_()
