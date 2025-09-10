from PyQt5.QtWidgets import *
from PyQt5.QtGui import QIcon
import sys 
# 导入串口模块
import serial

from ui.Ui_serialwindow import Ui_SerialWindow
from ui.Ui_unt import Ui_form
# 导入串口工具模块
import serial.tools.list_ports

# 导入线程模块
import threading

class SerialApp(QWidget):
    def __init__(self):
        super().__init__()
        self.ser = None  # 初始化串口对象为None
        self.initUI()
        # 初始化接收线程
        self.receive_thread = threading.Thread(target=self.receive_data, daemon=True)
        
    def initUI(self):
        self.ui = Ui_form()
        self.ui.setupUi(self)
        # 初始化连接和槽
        # comboBox_4 是串口号初始化 后增加 信号和槽，先清空再 读取当前串口号
        self.ui.comboBox_4.clear()
        self.ui.comboBox_4.addItems([port.device for port in serial.tools.list_ports.comports()])
        # comboBox_3 是波特率初始化 后增加 57600
        self.ui.comboBox_3.addItem('57600')
        
        # 设置按钮初始文本
        self.ui.pushButton.setText("连接设备")
        
        # pushButton是连接按钮当前是 ：断开连接（已连接）增添信号和槽  与连接函数connect_device
        self.ui.pushButton.clicked.connect(self.connect_device)
        
        # pushButton_2 是发送按钮  信号和槽  与发送函数send_data
        self.ui.pushButton_2.clicked.connect(self.send_data)
    def connect_device(self):
        if self.ui.pushButton.text() == "连接设备":
            # 获取选中的串口
            port = self.ui.comboBox_4.currentText()
            # 获取选中的波特率
            baudrate = self.ui.comboBox_3.currentText()
            # 打开串口
            self.ser = serial.Serial(port, baudrate)
            # 改变按钮文本
            if self.ser.is_open:
                self.ui.pushButton.setText("关闭设备")
                print("连接成功")
        else:
            self.ser.close()
            self.ui.pushButton.setText("连接设备")
            print("关闭成功")
    def send_data(self):
        if self.ser and self.ser.is_open:
            # 获取发送框的文本plainTextEdit
            data = self.ui.plainTextEdit.toPlainText()
            # 发送数据
            self.ser.write(data.encode())
            print("发送成功")
            
        else:
            # 提示用户先连接设备
            QMessageBox.warning(self, "警告", "请先连接设备")
    def receive_data(self):
        while True:
            if self.ser and self.ser.is_open:
                try:
                    # 读取数据
                    data = self.ser.read(self.ser.in_waiting or 1)
                    # 转换为字符串
                    data_str = data.decode()
                    # 显示在接收框
                    self.ui.textBrowser.append(data_str)
                except Exception as e:
                    print(f"接收数据时出错: {e}")
            else:
                break
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = SerialApp()
    window.show()
    sys.exit(app.exec_())
