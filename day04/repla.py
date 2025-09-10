import os
import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QMessageBox
from PyQt5.QtCore import Qt

class PyQtApp(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
        
    def initUI(self):
        # 设置窗口属性
        self.setWindowTitle('PyQt5 应用程序路径配置')
        self.setGeometry(300, 300, 400, 250)
        
        # 创建布局和控件
        layout = QVBoxLayout()
        
        title = QLabel('PyQt5 应用程序路径配置解决方案')
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 18px; font-weight: bold; margin: 10px;")
        
        info_text = (
            "此应用程序演示了如何正确配置PyQt5的路径。\n\n"
            "常见问题：\n"
            "• 缺少平台插件\n"
            "• 环境变量配置错误\n"
            "• 多个Python版本冲突"
        )
        info = QLabel(info_text)
        info.setStyleSheet("font-size: 12px; margin: 10px;")
        
        # 显示当前路径信息
        self.path_info = QLabel()
        self.update_path_info()
        self.path_info.setStyleSheet("background-color: #f0f0f0; padding: 10px; border-radius: 5px;")
        self.path_info.setWordWrap(True)
        
        # 按钮
        self.fix_button = QPushButton('尝试自动修复路径')
        self.fix_button.clicked.connect(self.attempt_fix)
        
        self.quit_button = QPushButton('退出应用程序')
        self.quit_button.clicked.connect(self.close)
        
        # 添加到布局
        layout.addWidget(title)
        layout.addWidget(info)
        layout.addWidget(self.path_info)
        layout.addWidget(self.fix_button)
        layout.addWidget(self.quit_button)
        
        self.setLayout(layout)
    
    def update_path_info(self):
        """更新路径信息显示"""
        python_path = sys.executable
        site_packages = None
        
        # 尝试查找site-packages路径
        for path in sys.path:
            if 'site-packages' in path:
                site_packages = path
                break
                
        qt_plugin_path = os.environ.get('QT_QPA_PLATFORM_PLUGIN_PATH', '未设置')
        
        info_text = (
            f"Python可执行文件: {python_path}\n"
            f"Site-packages路径: {site_packages if site_packages else '未找到'}\n"
            f"QT插件路径: {qt_plugin_path}"
        )
        
        self.path_info.setText(info_text)
    
    def attempt_fix(self):
        """尝试自动修复路径问题"""
        try:
            # 尝试自动查找并设置QT插件路径
            for path in sys.path:
                if 'site-packages' in path:
                    qt_plugins_path = os.path.join(path, 'PyQt5', 'Qt5', 'plugins', 'platforms')
                    if os.path.exists(qt_plugins_path):
                        os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = qt_plugins_path
                        QMessageBox.information(self, '成功', f'已设置QT插件路径为:\n{qt_plugins_path}')
                        self.update_path_info()
                        return
            
            # 如果自动查找失败，尝试其他常见路径
            common_paths = [
                os.path.join(os.path.dirname(sys.executable), 'Lib', 'site-packages'),
                os.path.join(os.path.expanduser('~'), 'AppData', 'Local', 'Programs', 'Python', 'Python39', 'lib', 'site-packages'),
                '/usr/lib/python3/dist-packages',
                '/usr/local/lib/python3.9/dist-packages'
            ]
            
            for path in common_paths:
                qt_plugins_path = os.path.join(path, 'PyQt5', 'Qt5', 'plugins', 'platforms')
                if os.path.exists(qt_plugins_path):
                    os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = qt_plugins_path
                    QMessageBox.information(self, '成功', f'已设置QT插件路径为:\n{qt_plugins_path}')
                    self.update_path_info()
                    return
            
            QMessageBox.warning(self, '修复失败', '无法自动找到QT插件路径。请手动检查PyQt5安装。')
            
        except Exception as e:
            QMessageBox.critical(self, '错误', f'修复过程中发生错误:\n{str(e)}')

def configure_qt_paths():
    """配置QT路径"""
    # 尝试自动检测并设置QT插件路径
    for path in sys.path:
        if 'site-packages' in path:
            qt_plugins_path = os.path.join(path, 'PyQt5', 'Qt5', 'plugins', 'platforms')
            if os.path.exists(qt_plugins_path):
                os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = qt_plugins_path
                break

if __name__ == '__main__':
    # 配置QT路径
    configure_qt_paths()
    
    # 创建应用程序
    app = QApplication(sys.argv)
    
    # 检查QT插件路径是否设置正确
    if 'QT_QPA_PLATFORM_PLUGIN_PATH' not in os.environ:
        # 如果自动设置失败，尝试使用用户指定的路径
        site_packages_path = r'C:\users\徐培皓\appdata\local\programs\python\python39\lib\site-packages'
        qt_plugins_path = os.path.join(site_packages_path, 'PyQt5', 'Qt5', 'plugins', 'platforms')
        if os.path.exists(qt_plugins_path):
            os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = qt_plugins_path
    
    # 创建并显示主窗口
    window = PyQtApp()
    window.show()
    
    # 运行应用程序
    sys.exit(app.exec_())