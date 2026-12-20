from socket import *

# 伺服器 IP 位址或是主機名稱(自動執行 DNS 查詢)
serverName = "127.0.0.1"

# 埠號
serverPort = 12000

# 建立 socket 物件。細節參考 UDPClient.py 的說明
clientSocket = socket(AF_INET, SOCK_STREAM)

# 建立 TCP 連線，包含位於傳輸層的三次握手，都在這裡執行完畢
clientSocket.connect((serverName, serverPort))

# 等待使用者輸入
sentence = input("Input lowercase sentence:")

# 將字串送入 TCP 連線，不需要像 UDP 的 sendto 一樣指定 IP 位址
clientSocket.send(sentence.encode())

# 等待訊息並印出
modifiedSentence = clientSocket.recv(1024)
print(modifiedSentence.decode())

# 關閉 socket，同時也會送出最後一筆 TCP 訊息給伺服端要求關閉。
clientSocket.close()