'''
# 递归函数
# 函数调用函数本身
'''
def func(n):
    # 5!
    if n == 1:
        return 1
    return n * func(n-1)
print(func(5))
