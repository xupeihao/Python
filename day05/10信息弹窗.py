from PyQt5.QtWidgets import *

# 插件一个应用程序
app = QApplication([])
# 创建一个显示窗口
window = QWidget()
window.setWindowTitle('显示按钮')
# 设置窗口位置和大小
window.setGeometry(500, 500, 500, 500)

btn = QPushButton('删除数据库')
def delete_db():
    reply = QMessageBox.question(window, '提示', '确定删除数据库吗？')
    if reply == QMessageBox.Yes:
        print('删除数据库')
    else:
        print('取消删除')
btn.clicked.connect(delete_db)

btn.setParent(window)




# 把窗口显示出来
window.show()

# 让qt程序一直运行
app.exec_()
