

def say():
    #局部变量
    a = 10
    print(a)
#print(a)

b = 20
def func2():
    #全局变量
    global b #声明b是全局变量
    b = 30   #修改全局变量b的值
    print(b)
    
func2() #在函数内部修改全局变量
print(b) #30
