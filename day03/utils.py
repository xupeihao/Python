version = '1.0.0'
DEBUG = True

def add(a, b):
    return a + b

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def say_hello(self):
        print("hello")

print(__name__)
print(add(1,2))