from PyQt5.QtWidgets import *
from PyQt5.QtGui import QIcon
import sys



# 插件一个应用程序
app = QApplication([])

# 实例化一个窗口
window = QWidget()

from lock_wodget import LockWidget
#lock_widget内部定义了 class LockWidget(QWidget):
# ModuleNotFoundError: No module named 'lock_widget'
lock_widget = LockWidget()
lock_widget.show()


# # 把窗口显示出来
# window.show()

# 让qt程序一直运行
app.exec_()
