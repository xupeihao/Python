from PyQt5.QtWidgets import *

# 插件一个应用程序
app = QApplication([])

# 创建一个显示窗口
window = QWidget()
window.setWindowTitle('表单布局')

# 设置窗口位置和大小
window.setGeometry(100, 100, 500, 500)

username = QLineEdit()
formlayout = QFormLayout()
formlayout.addRow('用户名:', username)


password = QLineEdit()
password.setEchoMode(QLineEdit.Password)
formlayout.addRow('密码:', password)

confirm_password = QLineEdit()
confirm_password.setEchoMode(QLineEdit.Password)
formlayout.addRow('确认密码:', confirm_password)

formlayout.addRow('个性签名:', QTextEdit())

# 提交按钮
submit_btn = QPushButton('确认')
formlayout.addRow('提交:', submit_btn)

# 把布局添加到窗口
window.setLayout(formlayout)

# 给提交按钮绑定信号和槽
def submit_slot():
    print('提交按钮被点击了')
    print('用户名:', username.text())
    print('密码:', password.text())
    print('确认密码:', confirm_password.text())
    
submit_btn.clicked.connect(submit_slot)

# 把窗口显示出来
window.show()

# 让qt程序一直运行
app.exec_()
