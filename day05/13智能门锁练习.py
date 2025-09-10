from PyQt5.QtWidgets import *

# 插件一个应用程序
app = QApplication([])
# 创建一个显示窗口
window = QWidget()
window.setWindowTitle('智能门锁')
# 设置窗口位置和大小
window.setGeometry(500, 500, 500, 500)

# 垂直布局
layout = QVBoxLayout()
# 将垂直布局添加到窗口
window.setLayout(layout)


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

orders = {
    "1":{
        "msg":"登记用户",
        "cmds":{
            "1.登记管理员",
            "2.登记普通用户",
            "3.登记临时用户"
        }
    },
    "2":{
        "msg":"删除用户",
        "cmds":{
            "1.编号删除",
            "2.比对删除",
            "3.整组删除"
        }
    }
}


user_input = ''
if_admin = False
password = '123456'
current_menu = '一级菜单'
# 给按钮添加单击事件    
def callback(btn):
    global user_input
    global current_menu
    global if_admin
    key = btn.text()
    # 记录用户输入
    user_input += key
    print(f'key:{key},user_input:{user_input}')
    # 0#进入管理员模式
    # 123...#进入普通用户开锁模式
    
    
    if key == '#':
        
        if user_input == '0#':
            print('管理员模式')
            if_admin = True
            for k,v in orders.items():
                print(f'k:{k},v:{v["msg"]}')
        else:
            print('普通用户模式')
            if_admin = False
                # 比对密码是否正确
            if user_input == password+'#':
                print('密码正确')
            else:
                print('密码错误')
        print('确认')
        user_input = ''
    if if_admin :   
        if current_menu == '一级菜单':
            if user_input == '1':
                print('登记管理员')
            elif user_input == '2':
                print('登记普通用户')
            
        # if user_input in "1":
        #     menu1 = orders['2']
        #     current_menu = menu1['msg']
        #     for k,v in orders.items():
        #         print(f'k:{k},v:{msg}')
            
        
        
            
        
    
btn1.clicked.connect(lambda:callback(btn1))   
btn2.clicked.connect(lambda:callback(btn2))
btn3.clicked.connect(lambda:callback(btn3))
btn4.clicked.connect(lambda:callback(btn4))
btn5.clicked.connect(lambda:callback(btn5))
btn6.clicked.connect(lambda:callback(btn6))
btn7.clicked.connect(lambda:callback(btn7))
btn8.clicked.connect(lambda:callback(btn8))
btn9.clicked.connect(lambda:callback(btn9))
btn10.clicked.connect(lambda:callback(btn10))
btn11.clicked.connect(lambda:callback(btn11))
btn12.clicked.connect(lambda:callback(btn12))






# 把窗口显示出来
window.show()

# 让qt程序一直运行
app.exec_()
