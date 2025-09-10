from PyQt5.QtWidgets import QApplication, QWidget, QPushButton
import sys
import os
# 设置QT平台插件路径
site_packages_path = r'c:\users\徐培皓\appdata\local\programs\python\python39\lib\site-packages'
qt_plugins_path = os.path.join(site_packages_path, 'PyQt5', 'Qt5', 'plugins', 'platforms')
os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = qt_plugins_path


def func():
    print("按下按钮啦，火箭发射！")


# 1.创建应用程序
app = QApplication(sys.argv)

# 2.创建窗口
w = QWidget()

window.setGeometry(300, 100, 1500, 1200)
# 窗口的标题
window.setWindowTitle("我在黑马学习嵌入式")
# 修改窗口标题
w.setWindowTitle('普通按钮')

"""------------------ 显示普通按钮 ------------------"""
btn = QPushButton()
# 添加按钮提示
btn.setText('发射')
# 给按钮添加点击事件
btn.clicked.connect(func)
# 展示按钮
btn.setParent(w)

# 3.显示窗口
w.show()

# 4.等待窗口停止
sys.exit(app.exec())
