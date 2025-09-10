import socket

# 创建tcp套接字
sock_server = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
# 绑定ip和端口 ''表示绑定当前主机的所有ip
sock_server.bind(('',8888))
# 监听 最多128个
sock_server.listen(128)
print('等待客户端连接')

# 等待客户端连接
client_socket,client_addr = sock_server.accept()#等待客户端连接 阻塞
print(client_socket,client_addr)

# 接收数据
data = client_socket.recv(1024)#阻塞
print(data)

# 释放资源
sock_server.close()
