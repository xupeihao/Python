num = int(input("请输入一个三位数:"))

ge = num % 10
shi = num // 10 % 10
bai = num // 100

if num == ge**3 + shi**3 + bai**3:
    print("是水仙花数")
else:
    print("不是水仙花数")
