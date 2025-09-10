from PyQt5.QtWidgets import *
from playsound import playsound

# 插件一个应用程序
app = QApplication([])
# 创建一个显示窗口
window = QWidget()
window.setWindowTitle('普通开锁')
# 设置窗口位置和大小
window.setGeometry(100, 100, 500, 500)

# 垂直布局
layout = QVBoxLayout()
# 将垂直布局添加到窗口
window.setLayout(layout)

# 水平嵌套123
h_layout1 = QHBoxLayout()
btn1 = QPushButton('1')
h_layout1.addWidget(btn1)
btn2 = QPushButton('2')
h_layout1.addWidget(btn2)
btn3 = QPushButton('3')
h_layout1.addWidget(btn3)
# 把水平布局1添加到垂直布局
layout.addLayout(h_layout1)

# 水平嵌套456
h_layout2 = QHBoxLayout()
btn4 = QPushButton('4')
h_layout2.addWidget(btn4)
btn5 = QPushButton('5')
h_layout2.addWidget(btn5)
btn6 = QPushButton('6')
h_layout2.addWidget(btn6)
# 把水平布局2添加到垂直布局
layout.addLayout(h_layout2)

# 水平嵌套789
h_layout3 = QHBoxLayout()

btn7 = QPushButton('7')
h_layout3.addWidget(btn7)

btn8 = QPushButton('8')
h_layout3.addWidget(btn8)

btn9 = QPushButton('9')
h_layout3.addWidget(btn9)
# 把水平布局3添加到垂直布局
layout.addLayout(h_layout3)

# 水平嵌套*0#
h_layout4 = QHBoxLayout()

btn_star = QPushButton('*')
h_layout4.addWidget(btn_star)

btn0 = QPushButton('0')
h_layout4.addWidget(btn0)

btn_hash = QPushButton('#')
h_layout4.addWidget(btn_hash)
# 把水平布局4添加到垂直布局
layout.addLayout(h_layout4)

# 定义一个变量，用来存储用户输入的密码
orders = {
    "1":{
        "msg":"登记用户",
        "cmds":{
            "1":"登记管理员",
            "2":"登记普通用户",
            "3":"登记临时用户"
        }
    },
    "2":{
        "msg":"删除用户",
        "cmds":{
            "1":"编号删除",
            "2":"比对删除",
            "3":"整组删除"
        }
    }
}


userinput = ""
is_admin = False
flash_password = "123456"

# 当前的菜单位置
current_menu = "一级菜单"

# 给按钮添加单击事件 
def clack(btn):
    global is_admin,current_menu
    global userinput
    global flash_password
    key = btn.text()
    userinput+=key
    print(f"key:{key},userinput:{userinput}")
    
    # 0# 进入到管理员模式
    # 123456# 进入到普通开锁模式
    if key == "#":
        if userinput == "0#":
            print("进入到管理员模式")
            playsound("yy_jinruguanliy.mp3")
            current_menu = "一级菜单"
            playsound("yy_1Jcaidan.mp3")
            is_admin = True
        elif current_menu == "登记管理员":
            # 判断密码长度，如果是7位取消最后的#号并替换密码
            if len(userinput) == 7:
                # 取消最后的#号
                userinput = userinput.replace("#","")
                flash_password = userinput
                print("密码修改成功")
                playsound("yy_mmxiugaicg.mp3")
                current_menu = "一级菜单"
                is_admin = False
            else:
                print("密码长度错误")
                playsound("yy_mmchangduchuow.mp3")
        else:
            is_admin = False 
            # 判断密码是否正确
            if userinput == flash_password + '#':
                print("密码正确")
                playsound("yy_mmzhengque.mp3")
            else:
                print("密码错误")
                playsound("yy_mmcuowu.mp3")
                
                
        userinput = ""
    
    if is_admin: 
        if current_menu == "一级菜单":
            # 输出一级菜单内容
            for k,v in orders.items():
                print(f"语音提示：{k},{v['msg']}")
                
            # 判断用户的输入
            print("userinput=",userinput)
            # 如果用户输入1则进入登记用户的二级菜单
            if userinput == "1":
                current_menu = "登记用户"
                # 输出登记用户的二级菜单
                for k,v in orders["1"]["cmds"].items():
                    print(f"语音提示：{k},{v}")
                # 清空用户输入
                playsound("yy_dengjiyonghu.mp3")
                userinput = ""
                # 判断用户输入
                
            elif userinput == "2":
                current_menu = "删除用户"
                # 输出删除用户的二级菜单
                
                for k,v in orders["2"]["cmds"].items():
                    print(f"语音提示：{k},{v}")
                # 清空用户输入
                playsound("yy_shanchuyonghu.mp3")
                userinput = "" 
        elif current_menu == "登记用户":
            if userinput == "1":
                current_menu = "登记管理员"
                playsound("yy_dengjiguanliyuan.mp3")
                userinput = ""
            elif userinput == "2":
                current_menu = "登记普通用户"
            elif userinput == "3":
                current_menu = "登记临时用户"
        
            
            
# 设置按键单击事件
btn1.clicked.connect(lambda:clack(btn1))
btn2.clicked.connect(lambda:clack(btn2))
btn3.clicked.connect(lambda:clack(btn3))
btn4.clicked.connect(lambda:clack(btn4))
btn5.clicked.connect(lambda:clack(btn5))
btn6.clicked.connect(lambda:clack(btn6))
btn7.clicked.connect(lambda:clack(btn7))
btn8.clicked.connect(lambda:clack(btn8))
btn9.clicked.connect(lambda:clack(btn9))
btn0.clicked.connect(lambda:clack(btn0))
btn_star.clicked.connect(lambda:clack(btn_star))
btn_hash.clicked.connect(lambda:clack(btn_hash))



# 把窗口显示出来
window.show()

# 让qt程序一直运行
app.exec_()
