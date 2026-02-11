import socket
import os

# 1. 创建套接字
s = socket.socket()
# 2. 连接服务端（这里的IP要填服务端的真实IP）
s.connect(('192.168.2.103', 8080))

# 3. 接收服务端的指令
while True:
    choice = s.recv(1024).decode()
    if not choice:
        break
    if choice == '1':
        # 关机命令
        os.system('shutdown /s /t 60')
    elif choice == '2':
        # 重启命令
        os.system('shutdown /r /t 60')
    elif choice == '3':
        break

# 关闭连接
s.close()