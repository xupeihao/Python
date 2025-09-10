import random
while True:

    my = int(input("请输入您的选择:1.石头 2.剪刀 3.布"))

    com = random.randint(1, 3)
    print("您出的是:", my)
    print("电脑出的是:", com)
    
    if my == com:
        print("平局")
    elif( my == 1 and com == 2) or (my == 2 and com == 3) or (my == 3 and com ==1):
        print("我赢了")
    else:
        print("我输了")


    print("游戏结束")
    