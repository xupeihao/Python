'''
if 条件:
    条件成立时，要做的事情
    ……
'''
age = int(input("请输入您的年龄:"))
if age >= 18:
    #必须缩进四个空格或者一个tab
    print("您已经成年了:欢迎来到大超市")
    print("1")
    print("2")
elif age >= 15 and age < 18:
    print("您是个青少年,欢迎来到中超市")

    print("1")
    print("2")
else:
    
    print("3")
    print("4")
