import socket
import threading

# 接待员
def client_handler(client_socket,client_addr):
    print('客户端连接成功',client_addr)
    while True:
        # 接收数据
        data = client_socket.recv(1024)#阻塞
        if data == b'':
            break
        # 把二进制数据转成字符串
        print(data)

        # 发送数据
        while True:
            client_socket.send('ni hao'.encode())
        
# 创建tcp套接字
sock_server = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
# 绑定ip和端口 ''表示绑定当前主机的所有ip
sock_server.bind(('',8888))
# 监听 最多128个
sock_server.listen(128)
print('等待客户端连接')


while True:
    # 等待客户端连接
    # 接待员
    client_socket,client_addr = sock_server.accept()#等待客户端连接 阻塞
    t = threading.Thread(target=client_handler,daemon=True,args=(client_socket,client_addr))
    # 启动线程
    t.start()
    

