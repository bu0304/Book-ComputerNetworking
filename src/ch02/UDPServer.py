from socket import * # 匯入 socket 模組

# 埠號
serverPort = 12000

# 參考 UDPClient.py 的說明
serverSocket = socket(AF_INET, SOCK_DGRAM)

# 指派埠號 12000 給這個 socket。
# 當一個封包指定這台伺服器 IP 位址和埠號 12000，作業系統會將封包交給這個 socket。
#
# 參數是一個 tuple (IP 位址或主機名稱, 埠號)
# 通常一台主機可以有多個網路介面，例如 Wi-Fi，有線網路，本機迴路，虛擬網卡等等，他們有各自的 IP 位址，如果參數指定空字串 ""，
# 表示無論封包從哪一個網路介面進到主機，都可以交給這個 socket。
serverSocket.bind(("", serverPort))

print("The server is ready to receive")

while True:
    message, clientAddress = serverSocket.recvfrom(2048) # 參考 UDPClient.py 的說明
    modifiedMessage = message.decode().upper() # 將位元組轉字串再轉大寫
    serverSocket.sendto(modifiedMessage.encode(), clientAddress) # 參考 UDPClient.py 的說明