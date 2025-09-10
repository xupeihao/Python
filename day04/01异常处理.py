# a = 10
# b = 0
# c = a / b
#ZeroDivisionError: division by zero
# print(c)


# NameError: name 'c' is not defined
# print(c)

def div(a,b):
    try:
        c = a / b
        print(c)
        print(abc)
        return 
    except Exception as e:
        print('程序错误')
        print(e)



div(10,0)

print("程序执行结束")

# 异常捕获
# try:
#     c = a / b
# except ZeroDivisionError:
#     print('除0错误')