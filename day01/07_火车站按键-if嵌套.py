
has_ticket = input("请出示您的车票:")
#先检查是否有票
if has_ticket == "有":
    print("您有票,请进站")
    has_knife = input("请出示您的刀:")
    if has_knife == "有":
        length = int(input("请输入您的长度:"))
        if length > 20:
            print("您的长度超出了范围，不能进站")
        else:
            print("您的长度在范围内,请进站")
    else:
        print("您没有刀,不能进站")
else:
    print("您没有票,请先买票")
