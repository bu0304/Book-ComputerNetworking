from socket import * # 匯入 socket 模組

# 建立 socket 物件。
# 不需要指定埠號，socket 套件只是薄封裝，底層是作業系統幫我們處理很多連線相關的事，包含自動選擇客戶端 socket 的埠號。
#
# 第一個參數 family 用於指定位址家族，例如 AF_INET 表示 IPv4，AF_INET6 表示 IPv6。
# 第二個參數 type 用於指定資料包(UDP)或串流(TCP)，例如 SOCK_DGRAM 表示 UDP，SOCK_STREAM 表示 TCP。
# 預設參數是 IPv4 + TCP。
clientSocket = socket(AF_INET, SOCK_DGRAM)

# input 是 py 內建函數，參數是提示詞，使用者可以在 CLI 輸入回答，該回答存進去 message 變數。
message = input("Input lowercase sentence:")

# 伺服器 IP 位址或是主機名稱(自動執行 DNS 查詢)
serverName = "127.0.0.1" 

# 埠號
serverPort = 12000 

# 送出封包，作業系統會自動將來源 IP 位址和埠號貼到封包上。
# message.encode() 將字串轉成位元組。
clientSocket.sendto(message.encode(), (serverName, serverPort))

# 等待封包
# 2048 表示緩衝區大小 2048 bytes。
# modifiedMessage 是封包裡的主要訊息。
# serverAddress 包含伺服端 IP 位址和埠號。
modifiedMessage, serverAddress = clientSocket.recvfrom(2048)

# 將位元組轉成字串後印出。
print(modifiedMessage.decode())

# 關閉 socket。
clientSocket.close()
