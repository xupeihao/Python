'''
● 用户名和密码格式校验程序
● 要求从键盘输入用户名和密码，分别校验格式是否符合规则
○ 如果符合，打印用户名合法，密码合法
○ 如果不符合，打印出不符合的原因，并提示重新输入
● 用户名长度6-20,用户名必须以字母开头
● 密码长度至少6位,不能为纯数字，不能有空格
'''
while True:
    username = input("请输入用户名:")
    
    if not username[0].isalpha():
        print("用户名必须以字母开头")
        continue

    if len(username) <6 or len(username) >20:
        print("用户名长度必须大于等于6,小于等于20")
        continue
        
    print("用户名校验完成")
    
    password = input("请输入密码:")
    
    if password.find(" ")!= -1:
        print("密码不能有空格")
        continue
    if password.isdigit():
        print("密码不能为纯数字")
        continue
    if len(password) <6:
        print("密码长度必须大于等于6")
        continue
    print("密码校验完成")
    print("用户名和密码校验完成")
    break
