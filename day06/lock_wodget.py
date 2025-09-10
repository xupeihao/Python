from PyQt5.QtWidgets import *

class LockWidget(QWidget):
    def __init__(self):
        super().__init__()
        # 垂直布局
        layout = QVBoxLayout()
        # 将垂直布局添加到窗口
        self.setLayout(layout)
        
        # 水平布局1
        h_layout1 = QHBoxLayout()
        btn1 = QPushButton('1')
        h_layout1.addWidget(btn1)
        btn2 = QPushButton('2')
        h_layout1.addWidget(btn2)
        btn3 = QPushButton('3')
        h_layout1.addWidget(btn3)

        # 把水平布局1添加到垂直布局
        layout.addLayout(h_layout1)


        # 水平布局2
        h_layout2 = QHBoxLayout()
        btn4 = QPushButton('4')
        h_layout2.addWidget(btn4)
        btn5 = QPushButton('5')
        h_layout2.addWidget(btn5)
        btn6 = QPushButton('6')
        h_layout2.addWidget(btn6)
        # 把水平布局2添加到垂直布局
        layout.addLayout(h_layout2)

        # 水平布局3
        h_layout3 = QHBoxLayout()
        btn7 = QPushButton('7')
        h_layout3.addWidget(btn7)
        btn8 = QPushButton('8')
        h_layout3.addWidget(btn8)
        btn9 = QPushButton('9')
        h_layout3.addWidget(btn9)
        # 把水平布局3添加到垂直布局
        layout.addLayout(h_layout3)

        # 水平布局4
        h_layout4 = QHBoxLayout()
        btn10 = QPushButton('*')
        h_layout4.addWidget(btn10)
        btn11 = QPushButton('0')
        h_layout4.addWidget(btn11)
        btn12 = QPushButton('#')
        h_layout4.addWidget(btn12)
        # 把水平布局4添加到垂直布局
        layout.addLayout(h_layout4)