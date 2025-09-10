from PyQt5.QtWidgets import *

# 插件一个应用程序
app = QApplication([])
# 创建一个显示窗口
window = QWidget()
window.setWindowTitle('显示按钮')
# 设置窗口位置和大小
window.setGeometry(100, 100, 500, 500)
# 创建一个垂直布局
layout = QVBoxLayout()

# 创建4个按钮
btn1 = QPushButton('按钮1')
btn2 = QPushButton('按钮2')
btn3 = QPushButton('按钮3')
btn4 = QPushButton('按钮4')

# 把按钮添加到布局
layout.addWidget(btn1)
layout.addWidget(btn2)
layout.addWidget(btn3)
layout.addWidget(btn4)

# 设置窗口布局
window.setLayout(layout)



# # 把按钮添加到布局
# layout.addWidget
# # 给按钮添加点击事件
# def btn_click():
#     print('按钮被点击了')

# # 把按钮的点击事件和函数关联起来
# btn.clicked.connect(btn_click)

# 把窗口显示出来
window.show()

# 让qt程序一直运行
app.exec_()
