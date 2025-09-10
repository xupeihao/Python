from PyQt5.QtWidgets import *

# 插件一个应用程序
app = QApplication([])
# 创建一个显示窗口
window = QWidget()
window.setWindowTitle('显示按钮')
# 设置窗口位置和大小
window.setGeometry(100, 100, 500, 500)

# 下拉框
combo = QComboBox()
combo.setParent(window)
combo.addItem('111')
combo.addItem('222')
combo.addItem('333')



# 把窗口显示出来
window.show()

# 让qt程序一直运行
app.exec_()
