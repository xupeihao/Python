container = '0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ_'
password = input("请输入密码:")
while True:

#遍历密码中的每一个字符
    for i in password:
        #判断字符是否在容器中
        if i not in container:
            print("密码不合法")
            break
    else:
            print("密码合法")
            break
