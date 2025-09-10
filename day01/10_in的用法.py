#使用in判断用户说的一句话
flag = "关灯" in "我要关灯"
print(flag)
human = "请你打开我家的灯"



while True:
    human = input("请输入你要说的话:")
    if ("开" in human) and ("灯" in human):
        print("开灯")
    elif ("关" in human) and ("灯" in human):
        print("关灯")
    else:
        print("我不理解")