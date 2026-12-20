from socket import * # 匯入 socket 模組

# 埠號
serverPort = 12000

# 參考 UDPClient.py 的說明。
#
# TCP 在伺服端分成接待 socket 和連線 socket:
# 接待 socket 負責三次握手，並建立連線 socket。
# 連線 socket 負責通訊。
serverSocket = socket(AF_INET, SOCK_STREAM)

# 參考 UDPServer.py 的說明
serverSocket.bind(("", serverPort))

# 監聽客戶端送來的 TCP 連線建立請求，底層作業系統收到請求之後，會自動完成三次握手，並放進佇列中等待 accept，佇列的數量上限是 1。
serverSocket.listen(1)

print("The server is ready to receive")

while True:
    connectionSocket, addr = serverSocket.accept() # 從佇列中取走一個已經完成三次握手的連線，並為這個連線建立 socket
    sentence = connectionSocket.recv(1024).decode() # 接收或取走客戶端訊息(客戶端先送訊息，伺服端可以稍後再 accept 並從緩衝區找到訊息)
    modifiedSentence = sentence.upper()
    connectionSocket.send(modifiedSentence.encode())
    connectionSocket.close() # 關閉連線 socket，客戶端仍可以找接待 socket 建立下一個 TCP 連線
