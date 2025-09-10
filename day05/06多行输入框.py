from PyQt5.QtWidgets import *

# 插件一个应用程序
app = QApplication([])
# 创建一个显示窗口
window = QWidget()
window.setWindowTitle('多行输入框')
# 设置窗口位置和大小
window.setGeometry(100, 100, 500, 500)

textedit = QTextEdit()
textedit.setParent(window)
textedit.setGeometry(100, 100, 300, 300)



# 把窗口显示出来
window.show()

# 让qt程序一直运行
app.exec_()
