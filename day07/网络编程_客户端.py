import socket
'''
通信相关：
    1,如何建立连接
    2,如何发送数据
    3,如何接收数据
    4,如何断开连接
'''
# 创建一个socket对象
# IPV4 TCP协议
sock_client = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
# 创建连接
# 192.168.42.32  8888
addr = ('192.168.42.224',8888)#0-1023电脑操作系统占用
# 经历三次握手建立连接
sock_client.connect(addr)
# 发送数据

sock_client.send('hello'.encode())#把字符串转成二进制数据

# 断开连接
sock_client.close()
