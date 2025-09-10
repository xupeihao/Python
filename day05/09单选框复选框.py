from PyQt5.QtWidgets import *

# 插件一个应用程序
app = QApplication([])
# 创建一个显示窗口
window = QWidget()
window.setWindowTitle('显示按钮')
# 设置窗口位置和大小
window.setGeometry(100, 100, 500, 500)

# 创建一个单选框
r1 = QRadioButton('性别')
r2 = QRadioButton('男')
r3 = QRadioButton('女')
# 创建一个水平布局
h_layout = QHBoxLayout()
h_layout.addWidget(r1)
h_layout.addWidget(r2)
h_layout.addWidget(r3)

# 设置窗口布局


# 创建一个复选框
c1 = QCheckBox('爱好')
c2 = QCheckBox('足球')
c3 = QCheckBox('篮球')
# 创建一个水平布局
h_layout2 = QHBoxLayout()
h_layout2.addWidget(c1)
h_layout2.addWidget(c2)
h_layout2.addWidget(c3)
# 设置窗口布局
window.setLayout(h_layout)
window.setLayout(h_layout2)
# 


# 把窗口显示出来
window.show()

# 让qt程序一直运行
app.exec_()
