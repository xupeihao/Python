from PyQt5.QtWidgets import *

# 插件一个应用程序
app = QApplication([])
# 创建一个显示窗口
window = QWidget()
window.setWindowTitle('注册表单')
# 设置窗口位置和大小
window.setGeometry(100, 100, 500, 500)
# 垂直布局
layout = QVBoxLayout()
# 将垂直布局添加到窗口
window.setLayout(layout)


# 第一行
layout1 = QHBoxLayout()
# 用户名
label1 = QLabel('用户名  :')
layout1.addWidget(label1)
# 输入框
lineedit1 = QLineEdit()
layout1.addWidget(lineedit1)
# 把水平布局1添加到垂直布局
layout.addLayout(layout1)

# 第二行
layout2 = QHBoxLayout()
# 密码
label2 = QLabel('密 码   :')
layout2.addWidget(label2)
# 输入框
lineedit2 = QLineEdit()
layout2.addWidget(lineedit2)
# 把水平布局2添加到垂直布局
layout.addLayout(layout2)

# 第三行
labebel1 = QLabel('性  别  :')
layout3 = QHBoxLayout()
layout3.addWidget(labebel1)
# 单选框
radio1 = QRadioButton('男')
layout3.addWidget(radio1)
# 单选框
radio2 = QRadioButton('女')
layout3.addWidget(radio2)
# 把水平布局3添加到垂直布局
layout.addLayout(layout3)

# 第四行 个性签名
layout4 = QHBoxLayout()
# 标签
label4 = QLabel('个性签名:')
layout4.addWidget(label4)
#输入框
lineedit4 = QLineEdit('请输入个性签名')
layout4.addWidget(lineedit4)
# 把水平布局4添加到垂直布局
layout.addLayout(layout4)

# 第五行 择偶要求
layout5 = QHBoxLayout()
# 标签
label5 = QLabel('择偶要求:')
layout5.addWidget(label5)
# 输入框
lineedit5 = QTextEdit()
layout5.addWidget(lineedit5)
# 把水平布局5添加到垂直布局
layout.addLayout(layout5)

# 第六行 提交按钮
layout6 = QHBoxLayout()
# 按钮
button = QPushButton('提交')
layout6.addWidget(button)
# 把水平布局6添加到垂直布局
layout.addLayout(layout6)

# 把窗口显示出来
window.show()

# 让qt程序一直运行
app.exec_()
