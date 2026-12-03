import socket
import threading
HOST = '127.0.0.1'
PORT = 8888
c = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
c.connect((HOST,PORT))
print(c.recv(1024).decode('utf-8'))
name = input("你的名字:")
c.send(name.encode('utf-8'))
def receive_meg():
    """专门负责收消息的线程"""
    while True:
        try:
            data = c.recv(1024)
            if not data:
                print("已断开链接连接")
                break
            print(f"\n{data.decode('utf-8')}")
        except Exception:
            pass
t = threading.Thread(target=receive_meg)
t.daemon = True
t.start()
while True:
    text = input("你说:")
    c.send(text.encode('utf-8'))
    if text == '/quit':
        break
c.close()

