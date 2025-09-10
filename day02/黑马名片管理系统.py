'''
名片管理系统
1. 程序启动，显示名片管理系统欢迎界面，并显示功能菜单
2. 用户用数字选择不同的功能：新建名片、显示名片、查询名片、退出系统
a. 用户名片需要记录用户的 姓名、电话、邮件
b. 显示名片可以列举出所有已经保存的名片
c. 如果查询到指定的名片，用户可以选择 修改、删除 名片
'''
#创建一个列表，用来保存所有的名片
students = [
    ["张三","13800000000","zhangsan@qq.com"],
    ["李四","13800000001","lisi@qq.com"],
    ["王五","13800000002","wangwu@qq.com"]
]
#添加
def add_student():
    #用户输入
    name = input("请输入姓名：")
    phone = input("请输入电话：")
    email = input("请输入邮箱：")
    #创建一个列表
    new_student = [name,phone,email]
    #将列表添加到列表中
    students.append(new_student)
    print("添加成功")
#显示
def show_student():
    #判断是否有名片
    if len(students) == 0:
        print("没有名片")
        return
    #打印表头
    print("姓名\t电话\t\t邮箱")
    #打印名片
    for student in students:
        print(f"{student[0]}\t{student[1]}\t{student[2]}")
    print("显示成功")
#查询
def search_student():
    #用户输入
    name = input("请输入姓名：")
    #判断是否有名片
    if len(students) == 0:
        print("没有名片")
        return
    #遍历列表
    for student in students:
        #判断姓名是否相等
        if student[0] == name:
            #打印名片
            print("姓名\t电话\t\t邮箱")
            print(f"{student[0]}\t{student[1]}\t{student[2]}")
            #用户选择
            user_select = int(input("请输入您的选择：1. 修改 2. 删除 3. 取消"))
            if user_select == 1:
                #用户输入
                phone = input("请输入电话：")
                email = input("请输入邮箱：")
                #修改
                student[1] = phone
                student[2] = email
                print("修改成功")
            elif user_select == 2:
                #删除
                students.remove(student)
                print("删除成功")
            elif user_select == 3:
                print("取消")
            else:
                print("输入错误")
                exit()
            #跳出循环
            break
    else:
        print("没有找到")
#程序启动，显示欢迎界面
while True:
    print("*"*20)
    print("1. 新建名片")
    print("2. 显示所有名片")
    print("3. 查询名片")
    print("4. 退出系统")
    print("*"*20)

    #用户选择
    user_select = int(input("请输入您的选择："))
    if user_select == 1:
        print("新建名片")
        add_student()
    elif user_select == 2:
        print("显示所有名片")
        show_student()
    elif user_select == 3:
        print("查询名片")
        search_student()
    elif user_select == 4:
        print("退出系统")
        exit()
    else:
        print("输入错误")
        exit()