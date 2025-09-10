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

# 给按钮添绑定信号和槽
def click_slot():
    print('按钮被点击了')

# 把信号和槽关联起来
btn.clicked.connect(click_slot)

# 把窗口显示出来
window.show()

# 让qt程序一直运行
app.exec_()
