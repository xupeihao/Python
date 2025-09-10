from PyQt5.QtWidgets import *

# 插件一个应用程序
app = QApplication([])
# 创建一个显示窗口
window = QWidget()
window.setWindowTitle('显示按钮')
# 设置窗口位置和大小
window.setGeometry(100, 100, 500, 500)

# 创建2个按钮
btn = QPushButton('按钮')
btn2 = QPushButton('按钮2')

# # 移动2号按钮
# btn2.move(100, 100)

# # 把按钮添加到窗口
# btn.setParent(window)
# btn2.setParent(window)

# 创建一个水平布局
layout = QHBoxLayout()

# 把按钮添加到布局
layout.addWidget(btn)
layout.addWidget(btn2)

# 设置窗口布局，让window使用layout布局
window.setLayout(layout)

# 给按钮添加点击事件
def btn_click():
    print('按钮被点击了')

# 把按钮的点击事件和函数关联起来
btn.clicked.connect(btn_click)

# 把窗口显示出来
window.show()

# 让qt程序一直运行
app.exec_()
