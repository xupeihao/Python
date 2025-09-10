from PyQt5.QtWidgets import *

# 插件一个应用程序
app = QApplication([])
# 创建一个显示窗口
window = QWidget()
window.setWindowTitle('显示按钮')
# 设置窗口位置和大小
window.setGeometry(500, 500, 500, 500)

btn = QPushButton('点我')
def btn_click():
    name, ok = QInputDialog.getText(window, '输入姓名', '请输入姓名：')
    if ok:
        print(name)
    else:
        print('取消输入')
btn.clicked.connect(btn_click)

btn.setParent(window)

    




# 把窗口显示出来
window.show()

# 让qt程序一直运行
app.exec_()
