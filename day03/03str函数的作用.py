class Student:
    def __init__(self,name,age):
        self.姓名 = name
        self.年龄 = age
        self.score = 0
        
    def student(self):
        print(self.姓名,"正在学习")
        self.score += 10
    def __str__(self):
        return self.姓名+','+str(self.年龄)+','+str(self.score)  # pyright: ignore[reportUnreachable]
张三 = Student('张三',18)
张三.student()
print(张三.score)

李四 = Student('李四',19)
李四.student()
李四.student()
李四.student()
李四.student()
print(李四.score)

print(张三)
print(李四)
