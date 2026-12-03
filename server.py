import socket
import threading
HOST = '0.0.0.0'  #监听所有网卡
PORT = 8888  #端口号
clients = [] #在线客户端列表（共享数据）
lock = threading.Lock()  #锁保护从clients
def broadcast(msg,sender=None):
    """给所有人发消息,sender是自己"""
    with lock:
        for c in clients[:]:
            if c != sender:
                try:
                    c.send(msg.encode('utf-8'))
                except Exception:
                    pass
def handle_client(conn,addr):
    """单个用户专属线程"""
    try:
        conn.send("欢迎来到聊天室!请输入你的名字:".encode('utf-8'))
        name = conn.recv(1024).decode('utf-8').strip()
        if not name:
            name = str(addr)
        with lock:
            clients.append(conn)
        broadcast(f"【系统】{name}进来了，当前在线{len(clients)}人")
        while True:
            data = conn.recv(1024)
            if not data:
                break
            text = data.decode('utf-8').strip()
            if text == '/quit':
                break
            broadcast(f"{name}:{text}",sender=conn)
    except Exception:
        pass
    with lock:
        if conn in clients:
            clients.remove(conn)
    try:
        broadcast(f"【系统】{name}离开了，当前在线{len(clients)}人")
    except Exception:
        pass
    conn.close()
    print(f"{addr}断开了连接")
def main():
    s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)
    s.bind((HOST,PORT))
    s.listen(5)
    print(f"聊天室服务已启动，端口{PORT}...")
    while(True):
        conn,addr = s.accept()
        print(f"新连接：{addr}")
        t = threading.Thread(target=handle_client,args=(conn,addr))
        t.daemon = True
        t.start()
if __name__ == "__main__":
    main()



