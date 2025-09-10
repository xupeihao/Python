from utils import version, add, Person, DEBUG
from uilts2 import version,add

import utils
import uilts2
import time
print(utils.version)
print(uilts2.add(1, 2))
print(utils.add(1, 2))
p = Person("张三", 18)
p.say_hello()
print(time.time())
print(time.localtime())

address = "http://www.baidu.com"

import urllib.request
response = urllib.request.urlopen(address)
print(response.read().decode('utf-8'))

# 解析HTML
from bs4 import BeautifulSoup
soup = BeautifulSoup(response.read().decode('utf-8'), 'html.parser')
print(soup)

