import socket

# 1. 创建套接字
s = socket.socket()
# 2. 绑定IP和端口（0.0.0.0表示监听所有网卡）
s.bind(('0.0.0.0', 8080))
# 3. 开始监听
s.listen(5)
print("服务端已启动，等待客户端连接...")

# 4. 接受客户端连接
conn, addr = s.accept()
print(f"客户端 {addr} 已连接")

# 设置功能
while True:
    print('1. 关机 2. 重启')
    choice = input('请选择：')
    # 发送指令给客户端
    conn.send(choice.encode())
    # 可以加个退出选项
    if choice == '3':
        break

# 关闭连接
conn.close()
s.close()