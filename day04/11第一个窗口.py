import sys
import os
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton

# 设置QT平台插件路径
site_packages_path = r'c:\users\徐培皓\appdata\local\programs\python\python39\lib\site-packages'
qt_plugins_path = os.path.join(site_packages_path, 'PyQt5', 'Qt5', 'plugins', 'platforms')
os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = qt_plugins_path

# 1. 创建QT应用程序
app = QApplication(sys.argv)

# 2. 创建一个显示对象
window = QWidget()

# 窗口的大小和位置（更合理的尺寸）
window.setGeometry(300, 100, 800, 600)

# 窗口的标题
window.setWindowTitle("我在黑马学习嵌入式")

# 创建按钮并设置文本
btn = QPushButton("发射", window)  # 直接在构造函数中设置文本

# 3. 将窗口显示出来
window.show()

# 4. 让程序始终运行
sys.exit(app.exec())
