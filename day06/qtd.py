from PyQt5.QtWidgets import *
import sys

# 插件一个应用程序
app = QApplication([])
windows = QWidget()

from ui.Ui_unt import Ui_form

ui_form = Ui_form()
ui_form.setupUi(windows)

# 定义一个槽函数，当点击发送按钮时执行
def on_send_clicked():
    print('已发送')

# 连接信号和槽：将发送按钮的clicked信号连接到on_send_clicked函数
ui_form.pushButton_2.clicked.connect(on_send_clicked)

# 把窗口显示出来
windows.show()

# 让qt程序一直运行
app.exec_()
