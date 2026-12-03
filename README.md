# 多线程聊天室

基于 Python socket + threading 的命令行多人聊天室。

## 运行方式

服务端：
    python server.py

客户端（可开多个终端）：
    python client.py

输入 /quit 退出聊天

## 知识点

- socket：bind / listen / accept / send / recv

- 端口重用：SO_REUSEADDR

- 字节与字符串：encode / decode

- 多线程：一个客户端一个线程

- 线程锁：Lock 保护在线列表

- 守护线程：daemon=True