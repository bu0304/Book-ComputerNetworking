# 第 2 章 應用層

- [2.1 網路應用的原理](#21-網路應用的原理)
  - [2.1.1 網路應用程式架構](#211-網路應用程式架構)
  - [2.1.2 行程通訊](#212-行程通訊)
  - [2.1.3 應用程式可使用的傳輸服務](#213-應用程式可使用的傳輸服務)
  - [2.1.4 網際網路所提供的傳輸服務](#214-網際網路所提供的傳輸服務)
  - [2.1.5 應用層協定](#215-應用層協定)
  - [2.1.6 本書所涵蓋的網路應用](#216-本書所涵蓋的網路應用)
- [2.2 資訊網和 HTTP](#22-資訊網和-http)
  - [2.2.1 HTTP 的概觀](#221-http-的概觀)
  - [2.2.2 非持續性與持續性連線](#222-非持續性與持續性連線)
  - [2.2.3 HTTP 的訊息格式](#223-http-的訊息格式)
  - [2.2.4 使用者與伺服器的互動 : Cookie](#224-使用者與伺服器的互動--cookie)
  - [2.2.5 網頁快取](#225-網頁快取)
  - [2.2.6 HTTP/2](#226-http2)
- [2.3 網際網路電子郵件](#23-網際網路電子郵件)
  - [2.3.1 SMTP](#231-smtp)
  - [2.3.2 郵件訊息格式](#232-郵件訊息格式)
  - [2.3.3 郵件存取協定](#233-郵件存取協定)
- [2.4 DNS - 網際網路目錄服務](#24-dns---網際網路目錄服務)
  - [2.4.1 DNS 所提供的服務](#241-dns-所提供的服務)
  - [2.4.2 綜觀 DNS 如何運作](#242-綜觀-dns-如何運作)
  - [2.4.3 DNS 記錄與訊息](#243-dns-記錄與訊息)
- [2.5 點對點檔案分送](#25-點對點檔案分送)

## 2.1 網路應用的原理

開發網路應用程式的核心，在於撰寫程式，在不同的終端系統上執行，並透過網路彼此通訊。但我們不需要編寫路由器和連結層交換器的軟體，這種設計，幫助大批的網路應用程式被開發和部署。

### 2.1.1 網路應用程式架構

開發網路應用程式之前，要先選擇應用程式架構(application architecture):

- 客戶端-伺服端架構(client-server architecture)
  - 有一台永遠開啟的伺服器主機，它會服務其他的客戶端主機，客戶端之間不會彼此通訊。
  - 伺服器會有一個眾所周知的固定位址，永遠開啟。
  - 案例: 資訊網，FTP，Telnet，電子郵件。
  - 如果一台主機不夠容納所有客戶端請求，我們會使用大型的主機群，有時稱為資料中心，來建立強大的虛擬伺服器。熱門的網際網路服務(Google,Bing,Amazon,eBay,Gmail, Yahoo Mail, Facebook, IG, Twitter)通常使用一個或多個資料中心。
- 點對點架構(P2P architecture)
  - P2P 架構對於資料中心伺服器只有最低的需求或是零需求，是高度去中心化的結構。對等點(peer) 之間會進行直接通訊，這些對等點通常是使用者在家中、學校、辦公室裡的電腦。例如檔案分享軟體 BitTorrent。
  - P2P 架構的自我擴展性(self-scalability) 很強，雖然每個對等點在請求檔案時都會產生工作負載，但是每個對等點也透過分享檔案給其他對等點來為系統增加服務容量，但安全性、效能、可靠性也有挑戰。

### 2.1.2 行程通訊

在終端系統執行的是一個個的行程(process)，在不同終端系統上，行程透過計算機網路彼此交換訊息(message)，例如:

- 資訊網應用:
  - 客戶端(client): 瀏覽器行程
  - 伺服端(server): 伺服器行程
- P2P 檔案分享系統:
  - 客戶端(client): 下載檔案的對等點
  - 伺服端(server): 上傳檔案的對等點

雖然同一個行程可能同時是客戶端和伺服端，例如 P2P，但就某次通訊會談而言，還是可以將其中一邊標記為客戶端，定義如下:

- 在一對行程的某次通訊會談中，開啟通訊，先聯繫另一個行程的會被標記為客戶端，等待被聯繫以開始會談的稱為伺服端。

socket:

- 大多數應用程式透過成對的通訊行程所構成，每一對行程透過 socket 軟體介面傳送和接收訊息。
- socket 是應用層和傳輸層之間的介面。一端在應用層，另一端在傳輸層。
- 應用程式開發者在 socket 的傳輸層那端只有極少的控制權:
  - 選傳輸協定。
  - 調整傳輸層參數，例如緩衝區大小和最大區段大小。

行程定址:

- 在網際網路傳送封包時，為了指定接收端行程時，需要指定兩個資訊:
  - IP 位址(IP Address): 主機以 IP 來識別，是一個 32 位元的量值(IPv4)。
  - 埠號(port number): 例如網站伺服器 80，郵件伺服器 25。

### 2.1.3 應用程式可使用的傳輸服務

開發應用程式時，怎麼選擇傳輸服務:

- 可靠的資料傳輸
  - 有些封包會遺失在計算機網路中，例如路由器緩衝區溢位。因此如果某個協定能夠保障資料的完整性，則此協定屬於可靠的資料傳輸(reliable data transfer)。電子郵件或是檔案傳輸需要這樣的協定。
  - 可容忍遺失的應用(loss-tolerant application)，例如傳統音訊和視訊，可以接受一定程度的封包遺失。
- 產出率
  - 產出率是接收端收到位元的速率，一些協定保證產出率可以維持在某個指定的速率以上。
  - 頻寬敏感性應用(bandwidth-sensitive application): 擁有產出率需求的應用，例如一些多媒體應用程式。
  - 彈性應用(elastic application) 則會依據當前的產出率，盡可能的利用，例如電子郵件、檔案傳輸、網頁傳輸。
- 時程
  - 例如某個時程保障傳送者送入 socket 的每個位元，都必須在 100ms 以內抵達接收者的 socket。
  - 互動式即時應用，例如網際網路電話、虛擬環境、遠端會議、多人遊戲。
- 安全性
  - 一些協定可以將資料加密，或是保證資料完整性與端點認證。

### 2.1.4 網際網路所提供的傳輸服務

前一節提及的都是計算機網路能夠提供的傳輸服務，如果將範圍縮小，只看網際網路所提供的傳輸服務，主要是 TCP 和 UDP。

TCP 服務模型:

- 連線導向服務(Connection-oriented service)
  - 開始傳送應用層資訊之前，TCP 會先交換傳輸層控制資訊(握手程序)。
  - 握手之後，TCP 連線已經存在於兩個行程的 socket 之間。這屬於全雙工連線(full-duplex connection)，因為兩個行程都可以透過該連線傳送訊息。
  - 應用程式完成訊息傳送後，TCP 連線會被切斷。
- 可靠的資料傳輸服務
  - 資料完整的按順序傳送，不會有位元遺漏。
- 壅塞控制機制
  - 為了網際網路的整體福祉著想，當傳送端和接收端之間的網路壅塞時，該機制會調節傳送端行程(不論是客戶端或伺服端)的流量。

UDP 服務模型:

- 極簡的輕量型傳輸協定
  - 只提供最低限度的服務，UDP 不會先進行連線和握手。
- 不可靠的資料傳輸服務
  - 當行程將訊息傳入 UDP socket，不一定所有訊息都會抵達接收端行程，就算抵達了，順序也不保證。
- 不包含擁塞控制機制
  - UDP 的傳送端可以依照任意速率將資料傳給下層(網路層)，但還是可能被其他中間連結限制。

TLS 服務模型:

- 傳輸層安全性協定(Transport Layer Security, TLS)
  - TCP 和 UDP 沒有提供任何加密方法，因此有人開發了 TCP 的強化版本，稱為 TLS，它包含傳統 TCP 的所有功能，以及加密、資料完整性、端點認證。
  - TLS 不是傳輸層協定，它的補強是在應用層實作的，TLS 跟 TCP 一樣也有自己的 socket API，應用程式將明文資料交給 TLS socket，經加密之後，再交給 TCP socket。

網際網路傳輸協定未提供的服務:

- TCP/UDP 不提供任何時程和產出率的保障。時間敏感的應用能運作多年，是因為應用程式本身設計得能應付，但延遲過大時仍然會受影響。
- 一些網路電話應用例如 Skype 可以容忍一些資料遺失，而且需要最低傳輸率才能運作，因此開發者偏好使用 UDP，藉此避開 TCP 的壅塞控制機制。但有些防火牆阻擋 UDP 流量，因此會將 TCP 作為備案。

### 2.1.5 應用層協定

應用層協定(application-layer protocol) 定義不同終端系統上的應用程式如何交換訊息:

- 訊息類型: 請求或回應
- 訊息類型的語法
- 欄位的意義
- 事情如何運行的規則

有些應用層協定詳載在 RFC 文件中，因此屬於公共領域，例如資訊網的應用層協定，也就是 HTTP (HyperText Transfer Protocol)。但一些其他應用層協定，例如許多 P2P 檔案分享系統的則具有專利。

資訊網(Web) 是一個客戶端-伺服器應用程式，包含許多元件，例如: 文件的格式標準(HTML)，網頁瀏覽器(Chrome, IE)，網頁伺服器(Apache)，應用層協定(HTTP)。

### 2.1.6 本書所涵蓋的網路應用

- 資訊網: HTTP 好理解，先討論。
- 電子郵件: 比較複雜，包含多個應用層協定。
- 目錄服務: DNS 為網際網路提供了目錄服務。
- 視訊串流
- P2P 應用

## 2.2 資訊網和 HTTP

1990 年代初期之前，網際網路主要由研究人員和大學生用來傳輸檔案、傳新聞、電子郵件，大多數人不知道網際網路。

1990 年代初期，一個新的應用程式，全球資訊網(World Wide Web) 吸引了一般大眾的注意，它提供:

- 隨選內容: 在需要的時候取得內容，不像傳統的電台和電視。
- 成為發布者: 任何人能夠輕易地在網路上提供資訊。
- 超連結和搜尋引擎: 方便在網路世界中導航。
- 照片和影片: 刺激感官。
- 表單、JS，其他工具: 跟網頁和網站互動。

### 2.2.1 HTTP 的概觀

超文件傳輸協定(HyperText Transfer Protocol, HTTP)

- 資訊網的應用層協定
- 定義了客戶端程式和伺服端程式如何交換訊息，以及它的格式。

網頁(Web page) (也稱為文件)

- 網頁由許多物件(object) 所構成。
- 大多數網頁都由基礎的 HTML 檔案(base HTML file)和數個參考物件所構成。例如某個網頁包含 HTML 文件和五個 JPEG 圖片，則該網頁包含六個物件。
- 基礎的 HTML 檔案會使用 URL 來參照其他物件，每個 URL 包含伺服器主機名稱和物件的路徑名稱。

物件(object)

- 可以用單一 URL 來定址的檔案，例如 HTML 檔、JPEG 圖片、JS 檔案、CSS 樣式表和視訊片段。
- URL 範例: http://www.someSchool.edu/someDepartment/picture.gif
  - 主機名稱: www.someSchool.edu
  - 路徑名稱: /someDepartment/picture.gif

網頁瀏覽器

- 例如 IE 或是 Chrome
- 實作的是 HTTP 的客戶端
- 本書在討論資訊網時，會交替使用瀏覽器和客戶端這兩個詞。

網站伺服器(Web Server)

- 例如 Apache 或是微軟的 Internet Information Server
- 實作 HTTP 的伺服端
- 儲存著 Web 物件，每個物件都可以用 URL 定址

HTTP 流程

- HTTP 使用 TCP 作為它下層的傳輸協定(而非 UDP)。
- HTTP 客戶端會先開啟與伺服器的 TCP 連線，連線建立後，瀏覽器行程和伺服器行程就會透過 socket 介面使用 TCP。
  - 客戶端將 HTTP 請求傳給 socket 介面，並從 socket 介面接收 HTTP 回應。
  - 伺服端從 socket 介面收到請求，並將回應傳給 socket 介面。
  - 當客戶端將訊息傳給 socket，這個訊息就離開了客戶端的掌握，而交由 TCP 接手，TCP 提供的是可靠的資料傳輸服務，所以 HTTP 不需要擔心資料遺失或是 TCP 如何復原遺失的資料。
- 無狀態協定(stateless protocol)
  - 伺服器回傳檔案給客戶端時，並不會記下客戶端的資訊，當客戶端幾秒內重複請求了相同檔案，伺服器會重新發送該物件，因此 HTTP 被稱為無狀態協定。
- HTTP 的原始版本稱為 HTTP/1.0 [RFC1945]，可追溯至 1990 年代初期。截至 2020 年，大多數 HTTP 傳輸都是透過 HTTP/1.1 [RFC7230] 進行，但也越來越多瀏覽器和網站伺服器支援 HTTP/2 [RFC7540]。

### 2.2.2 非持續性與持續性連線

非持續性連線(non-persistent connection) 的 HTTP

- 每一對 請求/回應 都透過個別的 TCP 連線來傳送。
- 假設有一份基礎的 HTML 和 10 張 JPEG 圖片放在伺服器上，HTML 檔案的 URL 為 http://www.someSchool.edu/someDepartment/home.index，則請求流程如下:
  1. HTTP 客戶端行程開啟一筆 TCP 連線到伺服器 www.someSchool.edu 的埠號 80，這是 HTTP 的預設埠號，同時客戶端和伺服端會各開啟一個 socket。
  2. HTTP 客戶端透過 socket 送出一筆 HTTP 請求訊息，這筆請求訊息包含路徑名稱，也就是 /someDepartment/home.index。
  3. HTTP 伺服端從 socket 收到該請求訊息，然後從 RAM 或是磁碟取得物件 /someDepartment/home.index，將該物件封裝進 HTTP 回應訊息，透過 socket 回覆。
  4. HTTP 伺服端會告知 TCP 請把 TCP 連線關閉。(TCP 會確定客戶端收到回應訊息才真的關閉)
  5. HTTP 客戶端收到回應訊息，TCP 連線終止。客戶端會從回應訊息裡面得知這是一份 HTML檔案，並檢視這份 HTML 檔案，然後發現它參照到 10 份 JPEG 物件。
  6. 針對每份被參照的 JPEG 物件，再重複一次前面四個步驟。
- HTTP 只定義客戶端和伺服端行程之間的通訊協定，並不干預瀏覽器怎麼解讀 HTML 網頁。
- 在上述例子中每筆 TCP 連線都會在伺服端送出物件之後關閉，不會繼續服務其他物件，同時先暫時省略了 TCP 連線是串列或並行的描述。
- 下圖展示的是請求一個基礎 HTML 檔案的時序圖
  - 來回時間(round-trip time, RTT): 一個小封包從客戶端到伺服端再回來的時間，包含處理延遲，佇列延遲，傳輸延遲(封包很小只有 header，所以這部分延遲很小)，傳播延遲。
  - 當使用者按下超連結，瀏覽器會開啟 TCP 連線，並進行三次握手(three-way handshake):
    - 第一次握手: 客戶端傳送一小段 TCP 區段(segment) 給伺服器。
    - 第二次握手: 伺服端會確認並回應一小段 TCP 區段。
    - 第三次握手: 客戶端會將 HTTP 請求訊息和第三次握手的 TCP 區段一起傳給伺服器。
  - 總時間是兩個 RTT 和傳送 HTML 檔案的傳輸時間。

![非持續性連線抓一個 HTML 檔：握手 1 RTT、請求與回應 1 RTT，再加上傳輸檔案的時間](images/ch02/nonpersistent-rtt.svg)

持續性連線(persistent connection) 的 HTTP

- 每一對 請求/ 回應 都透過重用同一條 TCP 連線。
- 非持續性連線的缺點
  - 對於每個請求物件，都必須建立和維護一個全新的連線，對於這些的每一個連線，都要配置 TCP 緩衝區，而且 TCP 變數必須保存在客戶端和伺服端。這對伺服器可能造成很大的負擔。
  - 每個物件都有兩個 RTT 的傳送延遲，一個 RTT 用於建立 TCP 連線，另一個 RTT 用於請求和接收物件。
- 使用 HTTP/1.1 持續性連線，伺服端回應物件之後，可以保持 TCP 連線開啟，讓一份基礎 HTML 和 10 個圖片共用一筆 TCP 連線。
- 通常 HTTP 伺服器會在連線閒置一段時間後關閉(可以設定逾時參數) 。
- HTTP 的預設模式是使用管線化的持續性連線。管線化是持續性連線上的一個加速方式，例如客戶端一次把 10 個圖片的請求按序送出，伺服器端也按序回應，都在同一個 RTT 裡。如果是非管線化，則必須等前一張圖片回應之後才送出下一張圖片的請求。

### 2.2.3 HTTP 的訊息格式

HTTP 規格 [RFC1945, RFC7230, RFC7540] 包含了 HTTP 訊息格式的定義，HTTP 訊息分成請求和回應。

HTTP 請求訊息的範例:

```txt
GET /somedir/page.html HTTP/1.1
Host: www.someschool.edu
Connection: close
User-agent: Mozilla/5.0
Accept-language: fr
```

- 訊息是用普通的 ASCII 文字撰寫，一般人可以看懂。
- 範例展示 5 行的 HTTP 請求訊息，但可以更多行，或是只有一行。
  - 每一行訊息的末尾都有一個歸位字元(carriage return)和換行字元(line feed)。最後一行會多跟隨一對歸位和換行。
- 請求行(request line): HTTP 請求訊息的第一行。
  - 請求行有三個欄位: 方法欄位、URL 欄位、HTTP 版本欄位。
  - 方法欄位包含 GET，POST，HEAD，PUT，DELETE。
  - URL 欄位是物件的路徑名稱。
  - HTTP 版本欄位是客戶端宣告它支援的 HTTP 版本。
- 標頭行(header line): HTTP 請求訊息的第一行以外的後續的行。
  - Host: www.someschool.edu
    - 客戶端想要連接的主機，雖然跟該主機的 TCP 連線已經建立，照理說不需要再指定主機，但是這資訊有幫助於:
      - 讓代理伺服器(快取伺服器)拿標頭行做 cache
      - 讓伺服器判斷你要哪一個 host，因為一台伺服器可以架設很多個網站(虛擬主機)
  - Connection: close
    - 跟伺服端說不要使用持續性連線。
  - User-agent: Mozilla/5.0
    - 對伺服器發出請求的使用者代理程式為何，例如 Mozilla/5.0 是一種 Netscape 的瀏覽器，但現在幾乎所有瀏覽器都用 Mozilla/5.0，這是為了相容性留下的歷史包袱。
    - 伺服器可以傳送相同物件的不同版本給對應的使用者代理程式。
  - Accept-language: fr
    - 客戶端希望收到法文版物件，如果伺服器沒有，則回應預設版本。

HTTP 請求訊息的一般格式

![HTTP 請求訊息的一般格式：請求行、標頭行、空白行、資料主體，右邊對照一個 POST 範例](images/ch02/http-request-format.svg)

- GET
  - 使用 GET 方法時，資料主體會是空的。
  - HTML 表單不一定要使用 POST 方法傳送請求，反而經常使用 GET 方法，將表單欄位的輸入資料加入 URL 當中，例如使用者在一個有兩個欄位的表單填寫了 monkeys 和 bananas，則 URL 的結構可能長這樣:
    - www.somesite.com/animalsearch?monkeys&bananas
- POST
  - 使用 POST 方法時，表單或 JSON 內容會放在資料主體裡，並且在標頭行說明物件類型(Content-Type)和位元組數(Content-Length)。
- HEAD
  - 類似 GET，當伺服器收到 HEAD 請求，會忽略請求的物件，只回應一則 HTTP 訊息。開發者除錯時使用。
- PUT
  - 讓使用者或應用程式可以上傳物件到伺服器。
- DELETE
  - 讓使用者或應用程式可以刪除伺服器上的物件。

HTTP 回應訊息的範例

```txt
HTTP/1.1 200 OK
Connection: close
Date: Tue, 18 Aug 2015 15:44:04 GMT
Server: Apache/2.2.3 (CentOS)
Last-Modified: Tue, 18 Aug 2015 15:11:03 GMT
Content-Length: 6821
Content-Type: text/html

(data data data data data ...)
```

- 這則 HTTP 回應訊息包含三個區塊
  - 狀態行(status line)
    - 有三個欄位: 協定版本(伺服器正在使用 HTTP/1.1)、狀態碼、狀態訊息。
  - 標頭行(header line)
    - Connection: close
      - 伺服器告訴客戶端，在送出訊息後就要關閉 TCP 連線。
    - Date: Tue, 18 Aug 2015 15:44:04 GMT
      - 伺服器建立 HTTP 回應的時間與日期。
    - Server: Apache/2.2.3 (CentOS)
      - 伺服器的種類。
    - Last-Modified: Tue, 18 Aug 2015 15:11:03 GMT
      - 該物件在伺服器上的最後修改時間與日期。
    - Content-Length: 6821
      - 該物件的位元組數
    - Content-Type: text/html
      - 該物件的類型，在 HTTP 協定中主要是看 Content-Type 而非副檔名。
  - 資料主體(entity body)
    - 訊息的實質內容，請求的物件本身。

HTTP 回應訊息的一般格式

![HTTP 回應訊息的一般格式：狀態行、標頭行、空白行、資料主體，右邊對照一個 201 Created 範例](images/ch02/http-response-format.svg)

- 狀態碼和用語(reason phrase)
  - 200 OK
    - 請求成功，相關資訊已經回傳。
  - 301 Moved Permanently
    - 物件已經永久搬移，新的 URL 會標記在 Location: 標頭中。
  - 400 Bad Request
    - 一般性的錯誤碼，伺服器無法理解該筆請求。
  - 404 Not Found
    - 請求的文件不在該伺服器上。
  - 505 HTTP Version Not Supported
    - 伺服器不支援請求的 HTTP 協定版本。

HTTP 規格定義了許多標頭行，可以讓瀏覽器、伺服器、快取伺服器插入到訊息中(message)，瀏覽器會根據瀏覽器的類型和版本，以及使用者的瀏覽器設定，例如語言，來產生標頭行。伺服器端也很類似，各種不同的產品，版本和設定都會影響標頭行。

### 2.2.4 使用者與伺服器的互動 : Cookie

HTTP 伺服器是無狀態的，這簡化了伺服器的設計，但開發者經常希望網站可以識別不同的使用者，基於限制存取和客製化內容的目的。現今大多數網站都會使用 Cookie [RFC 6265]。

Cookie 技術包含四項元件

- HTTP 回應訊息中的 cookie 標頭行
- HTTP 請求訊息中的 cookie 標頭行
- 保存於使用者終端系統，由瀏覽器管理的 cookie 檔。
- 伺服器裡的資料庫。

Cookie 的運作方式如圖

![cookie 的運作：伺服器用 Set-Cookie 發 ID，瀏覽器之後每次用 Cookie 標頭帶回，伺服器再用 ID 查資料庫](images/ch02/cookie.svg)

- 當使用者第一次打開這個網頁，伺服器會建立一份唯一的識別編號，放在資料庫和 HTTP 回應訊息的標頭行裡面: `Set-cookie: sid=a7f3` 。
- 瀏覽器收到 HTTP 回應訊息，看到 Set-cookie: 標頭之後，會將主機名稱和該編號紀錄在 cookie 檔案中，例如: `shop.example: sid=a7f3`。其中 shop.example 是主機名稱。
- 接下來每次請求網頁，瀏覽器都會查閱 Cookie 檔案，取出該網站的識別編號，然後放在 HTTP 請求訊息的標頭行裡面: `Cookie: sid=a7f3`。因此網站(伺服器)就能夠認出這名老顧客。

cookie 可以用來在無狀態的 HTTP 之上建立一個使用者會談層，讓伺服器在整個會談期間，能夠辨認該名使用者，雖然 cookie 可以優化使用者的體驗，但也有隱私權爭議，因為網站能夠知道使用者的相關資料，而且有可能將這些資料販賣給第三者。


### 2.2.5 網頁快取

網頁快取(Web cache)

- 也稱為代理伺服器(proxy server)，代替原始伺服器滿足 HTTP 請求的網路實體，有自己的磁碟儲存空間，並且會在磁碟中保存最近客戶端請求的物件副本。
- 使用者可以調整瀏覽器設定，讓每一筆 HTTP 請求都先導向網頁快取。
- 網頁快取同時是客戶端與伺服端:
  - 從瀏覽器接收請求並傳送回應時，它是伺服端
  - 傳送請求給原始伺服器並接收回應時，它是客戶端。

網頁快取的流程說明

- 瀏覽器想請求物件: http://www.someschool.edu/campus.gif
- 瀏覽器建立一筆 TCP 連線到網頁快取，並送出該物件的 HTTP 請求。
- 網頁快取會檢查本機上是否存在副本，如果有，則將副本物件放在 HTTP 回應訊息裡。
- 如果沒有，則網頁快取會開啟一筆 TCP 連線到原本的伺服器，並傳送該物件的 HTTP 請求。
- 當網頁快取收到物件，它會在本機上儲存一份副本，並將一份副本放在 HTTP 回應訊息裡面給瀏覽器。

網頁快取的效益

- 網頁快取能夠顯著降低客戶端請求的回應時間，特別是當客戶端與原始伺服器之間的瓶頸頻寬很小，但是客戶端與快取之間的瓶頸頻寬較高時。
- 網頁快取可以顯著減少機構到網際網路的連線連結上的資料流，藉由減少資料流，該機構就不必急著升級頻寬，從而降低成本。
- 網頁快取可以大幅減少網際網路的整體資訊網流量，增進所有其他應用的效能。

網頁快取的使用案例

![機構網路與網際網路之間的瓶頸：100 Mbps 的機構 LAN 透過 15 Mbps 的連線連結接到公用網際網路](images/ch02/institution-bottleneck.svg)

- 圖片說明
  - 上半部是公用網際網路，這些原始伺服器遍布於全球各地。
  - 下半部是一組機構網路，使用 100 Mbps 的 LAN，透過一台路由器和 15 Mbps 的連線連結和網際網路相連。
- 假設條件:
  - 每個請求的物件平均大小: 1 M 位元
  - 該機構的瀏覽器對原始伺服器發出請求的平均速率: 15 次請求/秒
  - HTTP 請求訊息小到可以忽略，只看 HTTP 回應訊息。
  - 圖中的網際網路端路由器，從轉送一筆 HTTP 請求(一份 IP 資料包) 到收到回應(多份 IP 資料包) 所花的平均時間: 2 秒鐘。非正式的說法稱這種延遲為網際網路延遲(Internet delay)。
- 總回應時間
  - 從瀏覽器請求物件到收到物件所花的時間，等於 LAN 延遲，連線延遲(兩台路由器之間的延遲)，網際網路延遲這三者的總和。
- 複習 1.4.2 提及過的流量強度:
  - 流量強度(traffic intensity) = La / R
  - 這是一個比值，大於 1 表示平均每秒抵達路由器的封包更多，佇列裡的封包持續增加。
- 計算流量強度
  - 注意流量強度的方向，在公式裡以每個請求 1 M 位元來做計算，所以這是 HTTP 回應訊息。
  - LAN 的流量強度 = (15 次請求 / 秒) \* (1 M 位元 / 請求) / (100 Mbps) = 0.15
    - 流量強度 0.15 通常只造成數十毫秒的延遲(比起網際網路的 2 秒延遲來說可以忽略)。
  - 連線連結的流量強度 = (15 次請求 / 秒) \* (1 M 位元 / 請求) / (15 Mbps) = 1
    - 流量強度接近 1 時，佇列延遲會非常大而且不斷增長，可能造成數分鐘甚至更長的延遲。
- 解決方案
  - 第一個解決方案是增加連線連結的頻寬
    - 機構花錢將 15 Mbps 增加到 100 Mbps，則連線連結的流量強度可以降至 0.15，只造成數十毫秒的佇列延遲(可忽略)。因此總回應時間剩下網際網路延遲的 2 秒。
  - 第二個解決方案是使用網頁快取
    - 機構購買並安裝一台網頁快取，放在機構的 LAN 裡面，成本通常不高，許多快取用的是廉價 PC 並執行免費的快取軟體。
    - 平均延遲時間 1.21 秒，比第一個解決方案還低，計算過程如下。
- 網頁快取
  - 擊中率(hit rate)
    - 快取可以滿足多少比例的請求，實際操作上通常是 0.2 ~ 0.7。
  - 假設條件:
    - 擊中率 0.4，如果命中快取，只需要 10 ms 的延遲 (快取放在 100 Mbps 的 LAN，所以延遲很低)。
    - 剩下 60% 的請求會通過連線連結，因此流量強度從 1.0 降低至 0.6，通常低於 0.8 的流量強度只會造成少量延遲，例如在 15 Mbps 的連結上，大約數十毫秒(可忽略)。
  - 平均延遲時間
    - 0.4 \* (10 ms) + 0.6 \* (2s + 10 ms) = 1.21 秒

內容傳遞網路 (Content Distribution Networks, CDN)

- 許多 CDN 公司在世界各地安裝網頁快取，遍布整個網際網路，因此把許多資料流量局部化了。
- 有分享式 CDN 和專用的 CDN，2.6 會詳盡討論。

有條件的 GET (conditional GET)

- 例如使用 GET 方法時，加上 If-Modified-Since: 標頭行，就是一種有條件的 GET。
- 運作流程
  - 代理快取發送一筆請求給網站伺服器
    ```txt
    GET /fruit/kiwi.gif HTTP/1.1
    Host: www.exotiquecuisine.com
    ```
  - 網站伺服器回應給代理快取
    ```txt
    HTTP/1.1 200 OK
    Date: Sat, 3 Oct 2015 15:39:29
    Server: Apache/1.3.0 (Unix)
    Last-Modified: Wed, 9 Sep 2015 09:23:24
    Content-Type: image/gif

    (data data data data data ...)
    ```
  - 代理快取將物件回應給瀏覽器，同時會將物件存在本機，並記錄該物件最後修改日期。
  - 一星期後，另一個瀏覽器請求同一個物件，快取會發出有條件的 GET 來查核，物件是否在網站伺服器遭到修改。(If-modified-since 等於一星期前快取收到的 Last-Modified)
    ```txt
    GET /fruit/kiwi.gif HTTP/1.1
    Host: www.exotiquecuisine.com
    If-modified-since: Wed, 9 Sep 2015 09:23:24
    ```
  - 如果該物件未被修改，則網站伺服器的回應為 304 且不包含物件。
    ```txt
    HTTP/1.1 304 Not Modified
    Date: Sat, 10 Oct 2015 15:39:29
    Server: Apache/1.3.0 (Unix)

    (empty entity body)
    ```

### 2.2.6 HTTP/2

- HTTP/1.1 [RFC 2068] 1997 年標準化，HTTP/1.1 [RFC 7230] 是在 2014 年的修訂版。
- HTTP/2 [RFC 7540] 2015 年標準化，截至 2020 年，大多數瀏覽器都支援 HTTP/2。
- HTTP/2 的主要目標
  - 在單一 TCP 連線上針對請求和回應啟用多工傳輸以減少感知到的延遲。
  - 訊息優先順序功能
  - 伺服器推播功能
  - 壓縮 HTTP 標頭欄位
- HTTP/2 沒有改變 HTTP 方法，狀態碼，URL，標頭欄位，而是改變資料在客戶端和伺服端之間的格式和傳輸方法。

隊首效應 (Head of Line, HOL)

- 持續性 TCP 連線可以減少伺服器的 socket 數量，但是透過單一 TCP 連線傳送網頁中的所有物件，會產生隊首效應(Head of Line, HOL)，例如一個影片片段需要很長的時間才能通過瓶頸連結，而小型物件只能在後方等待。
- 在 HTTP/1.1，瀏覽器通常會開啟多個平行 TCP 連線，來避免隊首效應，和獲得更多頻寬。雖然感知延遲減少了，但這個做法產生了更多伺服器端 socket，以及減少了 TCP 壅塞控制機制的效果。
- 在 HTTP/2，主要目標之一是減少或去除用於傳輸單一網頁的平行 TCP 數量，因此採用訊框機制。

HTTP/2 訊框機制

- 這裡的訊框跟連結層(L2) 的訊框無關，名詞剛好相同，因為訊框(frame)泛指前面有標頭，邊界清楚的一段資料，所以很多層都用這個詞。
- 訊框機制是 HTTP/2 最重要的改進，可以解決隊首阻塞，作法是將每個訊息分割成小型訊框，在同一個 TCP 連線上交錯傳送請求訊息和回應訊息。
  - 例如一個影片片段被分割成 1000 個訊框，另一個小物件只有 2 個訊框，則發送順序大概是: 影片第一個訊框→小物件第一個訊框→影片第二個訊框→以此類推。
- 訊框處理是由 HTTP/2 協定的訊框子層來完成，當伺服器要傳送 HTTP 回應，回應會先經過訊框子層，在那裡被分解成訊框，回應的標頭欄位成為一個訊框，回應的訊息主體被分解成一個或多個訊框。其他 HTTP 回應會一起在伺服器的訊框子層中，被交替傳輸給客戶端，當訊框抵達客戶端，會先在訊框子層重新組裝，變成原始的回應訊息之後由瀏覽器照常處理。
- 客戶端的 HTTP 請求也會被分解成訊框並交錯傳輸。
- 訊框子層還會對訊框做二進制編碼，二進制編碼在解析時更有效率，可以略為縮小訊框大小，也較不容易出錯。

訊息優先順序功能

- 開發者可以自訂請求的相對優先順序，以改善應用程式的效能。
- 客戶端向伺服器發送多個並行請求時，可以為每個訊息分配 1 ~ 256 之間的權重，數字越大表示優先順序越高。
- 客戶端也可以設定某個訊息相依的其他訊息 ID。

伺服器推播

- 伺服器可以針對單一請求發送多個回應，除了回應原始請求，還可以回應其他物件給客戶端。
- 因為 HTML 頁面已經指出渲染完整網頁需要哪些物件，因此伺服器可以先發送給客戶端。

HTTP/3 [RFC 9114]

- HTTP/3 專門設計用於 QUIC 上運作，在 2022-06 已經標準化，且大多數瀏覽器已經支援。
- QUIC 是一個新的 “傳輸” 協定，基於 UDP 協定之上，在應用層實作。
- QUIC 有多項適合 HTTP 的特性，例如訊息多工交錯傳輸，每個流的流量控制，低延遲連線建立，許多 HTTP/2 的特性都被 QUIC 涵蓋。

## 2.3 網際網路電子郵件

網際網路郵件系統有三個主要元件

- 使用者代理程式(user agent)
  - 讓使用者讀取、回覆、轉送、儲存和編寫訊息。
  - 例如 Microsoft Outlook，Apple Mail，網頁版 Gmail，手機上的 Gmail 應用程式。
- 郵件伺服器(mail server)
  - 每位收件者在他所屬的郵件伺服器裡面都會持有一個信箱(mailbox)，需要帳號密碼進行認證，才能讀取郵件。
  - 如果郵件伺服器發送信件失敗，該信件會保存在伺服器的訊息佇列(message queue)，大概每 30 分鐘嘗試一次，如果數天後仍無法成功傳送，伺服器會移除該訊息，並用一封電子郵件通知寄件者。
- 簡單郵件傳輸協定(Simple Mail Transfer Protocol, SMTP)
  - SMTP 是網際網路電子郵件的主要應用層協定，它使用 TCP 的可靠資料傳輸服務，將郵件從寄件者的郵件伺服器傳送到收件者的郵件伺服器。
  - 每一台郵件伺服器都會同時執行 SMTP 的客戶端與伺服端。

### 2.3.1 SMTP

SMTP (Simple Mail Transfer Protocol) [RFC 5321] 的原始版本比 HTTP 更早之前出現，它擁有一些古老的特性，例如每個郵件的訊息主體(包含標頭) 都必須使用 7 位元 ASCII，因為當時傳輸容量有限，但是在今日就有些困擾，因為它使得二進位的多媒體資料必須先編碼成 ASCII 才能透過 SMTP 傳送。(HTTP 傳送多媒體資料時不需要先將其編碼成 ASCII)

SMTP 的基本流程

![Alice 寄信給 Bob：代理程式交給 Alice 的郵件伺服器排進佇列，再用 SMTP 直接送到 Bob 的郵件伺服器、放進 Bob 的信箱](images/ch02/smtp-alice-to-bob.svg)

1. Alice 使用代理程式，填上 Bob 的電子郵件位址和撰寫訊息，並送出該訊息。
2. Alice 的代理程式將訊息傳送到他的郵件伺服器，訊息被放在佇列中。
3. Alice 的郵件伺服器上執行的 SMTP 客戶端，看到佇列中的訊息時，會開啟一筆 TCP 連線到 Bob 的郵件伺服器上執行的 SMTP 伺服端。
4. 在一些初始的 SMTP 握手程序之後，SMTP 客戶端將 Alice 的訊息傳入 TCP 連線。
5. SMTP 伺服端收到這則訊息，接著 Bob 的郵件伺服器將它放入 Bob 的信箱。
6. Bob 使用代理程式，讀取這則訊息。

SMTP 通常不會使用中介的郵件伺服器來傳送郵件，例如 Alice 的郵件伺服器和 Bob 的郵件伺服器之間相隔很遠，還是會建立直接的 TCP 連線。

要傳送郵件時，SMTP 客戶端會使用 TCP 建立連線到 SMTP 伺服端的埠號 25，並執行應用層的握手程序。以下範例在 TCP 連線建立之後緊接著發生:

```txt
S: 220 hamburger.edu // 狀態碼 + 網域
C: HELO crepes.fr // 打招呼指令 + 說明自己是誰
S: 250 Hello crepes.fr, pleased to meet you // 狀態碼 + 用語(類似 HTTP Code 旁邊的用語)
C: MAIL FROM: <alice@crepes.fr>
S: 250 alice@crepes.fr ... Sender ok
C: RCPT TO: <bob@hamburger.edu>
S: 250 bob@hamburger.edu ... Recipient ok
C: DATA

S: 354 Enter mail, end with "." on a line by itself
C: Do you like ketchup?
C: How about pickles?
C: .
S: 250 Message accepted for delivery
C: QUIT
S: 221 hamburger.edu closing connection
```

- S 表示 SMTP 伺服端(`hamburger.edu`)，C 表示 SMTP 客戶端(`crepes.fr`)。
- 客戶端發出了五則命令，依序是
  - HELO
  - MAIL FROM
  - RCPT TO
  - DATA
  - QUIT
- 客戶端發送的訊息為:
  ```txt
  C: Do you like ketchup?
  C: How about pickles?
  ```
- 客戶端會在每則訊息開始前使用 MAIL FROM，並在訊息結尾使用單獨的句號(.)，SMTP 選用的是持續性 TCP 連線，可以使用同一條 TCP 連線傳送其他訊息，所有訊息送出後使用 QUIT。
- 伺服器送出回覆給每個命令，每筆回覆都包含回覆碼和一些選用的英文解釋。

### 2.3.2 郵件訊息格式

RFC 5322 定義了郵件標頭行的確切格式

- 就像 HTTP，每行標頭行都是可讀的 ASCII 文字。
- 每行標頭行都是關鍵字，冒號，數值所組成。
- 必要的標頭行
  - From:
  - To:
- 選用的標頭行
  - Subject:
- 範例:
  ```txt
  From: alice@crepes.fr
  To: bob@hamburger.edu
  Subject: Searching for the meaning of life.

  (data data data data data ...)
  ```

### 2.3.3 郵件存取協定

SMTP 將訊息從 Alice 的郵件伺服器傳送到 Bob 的郵件伺服器，但 Bob 無法透過 SMTP 取回(pull)信件，因為 SMTP 是一個推送(push)協定。

現今有兩種方式，HTTP 和 IMAP，可以從郵件伺服器取回信件:

- Bob 使用網頁版電子郵件或是手機應用程式(Gmail)，則使用者代理程式會使用 HTTP 來取得電子郵件。
- Bob 使用 Microsoft Outlook 郵件客戶端，使用的是 RFC 3501 中定義的網際網路郵件存取協定(Internet Mail Access Protocol, IMAP)

## 2.4 DNS - 網際網路目錄服務

使用主機名稱(hostname) 或是 IP 位址(IP addresses) 來識別主機。

主機名稱範例:

- www.facebook.com
- www.google.com
- gaia.cs.umass.edu

IP 位址範例:

- 121.7.106.83

### 2.4.1 DNS 所提供的服務

人們偏好好記的主機名稱，而路由器偏好固定長度的 IP 位址，因此我們需要目錄服務將主機名稱轉譯成 IP 位址，這就是網域名稱系統(Domain Name System, DNS)。

DNS 說明

- DNS 是階層架構的分散式資料庫，同時 DNS 也是一種可以讓主機查詢該資料庫的應用層協定。
- DNS 伺服器通常執行 Berkeley Internet Name Domain (BIND) 軟體 (Unix 機器)。
- DNS 協定使用 UDP，埠號 53。
- DNS 協定經常被其他應用層協定使用，例如 HTTP 和 SMTP。

HTTP 使用 DNS 的流程範例

1. 使用者主機想要傳送 HTTP 請求訊息給網站伺服器
2. 使用者主機執行 DNS 應用的客戶端
3. 瀏覽器從 URL 取出主機名稱 www.someschool.edu，將其交給 DNS 應用的客戶端
4. DNS 客戶端傳送一筆查詢訊息，其中包含主機名稱，給 DNS 伺服器
5. DNS 客戶端會收到一份回覆，其中包含該主機名稱的 IP 位址
6. 瀏覽器收到來自 DNS 的 IP 位址，便開啟一筆 TCP 連線到位於該 IP 位址埠號 80 的 HTTP 伺服器行程。

從此例可以知道，DNS 會對使用它的網際網路應用造成額外延遲，但通常我們所需的 IP 位址都會被快取在鄰近的 DNS 伺服器，因此可以減少 DNS 網路流量和平均的 DNS 延遲。

DNS 的服務

- 主機名稱轉譯成 IP 位址
- 主機別名 (Host aliasing)
  - 名稱複雜的主機可能會有一或多個別名，例如 relay1.west-coast.enterprise.com 是正規主機名稱(canonical hostname)，它可能有兩個別名 enterprise.com 和 www.enterprise.com。
  - 應用程式可以呼叫 DNS，提供別名來取得該主機的正規主機名稱和 IP 位址。
- 郵件伺服器別名(Mail server aliasing)
  - Bob 的信箱是 bob@yahoo.mail，其中的 yahoo.mail 就是主機別名，更精確的說是郵件伺服器別名。yahoo.mail 的正規主機名稱可能長得像 relay1.west-coast.hotmail.com 之類的。
  - 郵件應用程式可以呼叫 DNS，提供別名來取得該主機的正規主機名稱和 IP 位址。
  - MX 紀錄(後續章節說明) 可以讓公司的郵件伺服器和網站伺服器擁有相同的主機名稱(別名)，例如都是 enterprise.com。
- 負載分配(Load distribution)
  - 一些忙碌的網站，例如 cnn.com，會使用多台重複的伺服器，在不同終端系統上執行，每台伺服器的 IP 位址不相同。DNS 資料庫會包含這組 IP 位址。
  - 使用 DNS 查詢時，輸入主機名稱 cnn.com，會得到一組 IP 位址，並且每次查詢時，這組 IP 位址的順序會改變，避免流量集中在特定的伺服器。

DNS 和 HTTP, FTP, SMTP 一樣是應用層協定，因為:

1. 使用客戶端-伺服端模式執行在彼此通訊的兩具終端系統
2. 仰賴下層的端到端傳輸協定

但是 DNS 和資訊網，檔案傳輸，電子郵件等應用差異很大，DNS 提供的是核心的網際網路功能，實作卻位於網路邊際的客戶端和伺服端。網際網路的一個設計原則是將複雜的功能放在網路邊際，DNS 符合這個設計原則。

### 2.4.2 綜觀 DNS 如何運作

集中式的單一 DNS 伺服器無法有效擴充，原因:

- 單點失效
- 大量的網路流量: 需要服務數億台終端系統的請求
- 遠距離集中式資料庫: 無法靠近所有區域，延遲很高
- 維護: 資料庫龐大且需要經常更新以記錄每一台新的主機。

因此 DNS 採用分散式資料庫的設計，以階層的方式遍佈在世界各地。

![部分的 DNS 伺服器階層：根 DNS 伺服器底下是 com、org、edu 的 TLD 伺服器，再往下是各網域的官方 DNS 伺服器](images/ch02/dns-hierarchy.svg)

DNS 伺服器有三類，它們以階層的方式編排:

- 根(root) DNS 伺服器
  - 查詢時，根伺服器提供 TLD 伺服器的 IP 位址。
  - 全世界有超過 1000 個根伺服器，是 13 個不同的根伺服器的副本，分佈在世界各地，由 12 個組織管理，最終由網際網路號碼分配局(Internet Assigned Numbers Authority, IANA) 進行協調。
  - 根伺服器清單可以在這裡查看: [https://www.iana.org/domains/root/servers](https://www.iana.org/domains/root/servers)。
- 高階網域(top-level domain, TLD) DNS 伺服器
  - 查詢時，TLD 伺服器提供官方 DNS 伺服器的 IP 位址。
  - 每個高階網域(com, org, edu, gov) 或是國家級的高階網域(uk, fr, ca, jp) 都有 TLD 伺服器。
- 官方(authoritative) DNS 伺服器
  - 如果機構有讓大眾使用的主機，例如網站伺服器或郵件伺服器，就必須在官方 DNS 伺服器提供 DNS 記錄，讓大眾可以將主機名稱對應到 IP 位址。
  - 機構可以選擇自己實作官方 DNS 伺服器，或者付費將記錄保存在某家服務供應商的官方 DNS 伺服器。

區域(local) DNS 伺服器

- 嚴格來說不屬於伺服器階層架構，但它位於 DNS 架構的核心。每家 ISP 都會提供用戶的主機一到多台區域 DNS 伺服器的 IP 位址(透過 DHCP，第四章介紹)。
- ISP 提供的區域 DNS 伺服器通常在主機附近:
  - 機構 ISP 提供的區域伺服器可能在同一個 LAN。
  - 家用 ISP 提供的區域伺服器只和用戶主機隔幾個路由器。
- 主機查詢 DNS 時，會向區域伺服器請求，區域伺服器扮演代理伺服器的角色，將請求轉送給 DNS 伺服器階層架構。

DNS 查詢流程

- 假設:
  - 主機`cse.nyu.edu`需要`gaia.cs.umass.edu`的 IP 位址
  - 主機`cse.nyu.edu`的區域 DNS 伺服器為 `dns.nyu.edu`
  - 主機`gaia.cs.umass.edu`的官方 DNS 伺服器為`dns.umass.edu`
- 流程
  - 主機`cse.nyu.edu`發送一筆 DNS 查詢給區域伺服器`dns.nyu.edu`。
  - 區域伺服器將查詢訊息傳送給根伺服器。
    - 根伺服器發現`edu`尾碼，因此回傳負責該尾碼的 TLD 伺服器的 IP 位址列表。
  - 區域伺服器將查詢訊息傳送給列表中的其中一台 TLD 伺服器。
    - TLD 伺服器發現`umass.edu`尾碼，因此回傳麻州大學的官方 DNS 伺服器`dns.umass.edu`的 IP 位址 。
  - 區域伺服器將查詢訊息傳送給官方 DNS 伺服器`dns.umass.edu`。
    - 官方 DNS 伺服器回傳`gaia.cs.umass.edu`的 IP 位址。
- 總共送出 8 筆 DNS 訊息，4 筆查詢訊息和 4 筆回覆訊息。
- 遞迴式查詢(recursive query)
  - 主機`cse.nyu.edu`向區域伺服器發送的 DNS 查詢屬於遞迴式，因為區域伺服器代表它去查詢，查到才回覆。
- 迭代式查詢(iterative query)
  - 區域伺服器依序向根伺服器，TLD 伺服器，官方伺服器發送的 DNS 查詢屬於迭代式。

DNS 快取 (DNS caching)

- 原理很簡單，在查詢鏈中，當 DNS 伺服器收到一對主機名稱和 IP 地址的查詢結果，就保存在自己的本機記憶體，有效時間通常是 2 天。
- DNS 大量的利用快取來改善延遲，只有極少數 DNS 查詢會用到根伺服器。

### 2.4.3 DNS 記錄與訊息

資源記錄(resource record, RR)

- 包含四項數值: (Name, Value, Type, TTL)
  - TTL: 資源記錄存活的時間，也就是要快取多久。
  - Name: 含義取決於 Type
  - Value: 含義取決於 Type
  - Type: 核心的有 A，NS，CNAME，MX 四種，其他有登記在 IANA 的還有數十種。
- 核心的 RR 種類(範例省略 TTL)
  - 一筆 Type A 記錄
    - Name 為主機名稱，Value 為該主機的 IP 位址
    - 範例: (relay1.bar.foo.com, 145.37.93.126, A)
  - 一筆 Type NS 記錄
    - Name 為網域，Value 為該網域的官方 DNS 伺服器主機名稱
    - 範例: (foo.com, dns.foo.com, NS)
    - 這類記錄用來在查詢鏈中進一步繞送 DNS 查詢。
  - 一筆 CNAME 記錄
    - Name 為別名，Value 為正規主機名稱
    - 範例: (foo.com, relay1.bar.foo.com, CNAME)
  - 一筆 MX 記錄
    - Name 為別名，Value 為正規主機名稱(郵件伺服器)
    - 範例: (foo.com, mail.bar.foo.com, MX)
- 如果主機`gaia.cs.umass.edu`的官方 DNS 伺服器為`dns.umass.edu`，則該伺服器會持有主機 `gaia.cs.umass.edu` 的 Type A 記錄。(非官方伺服器可能也會有該主機的 Type A 記錄在 DNS 快取中)。
- 假設某台 edu TLD 伺服器並非主機`gaia.cs.umass.edu`的官方 DNS 伺服器，則該伺服器會持有主機`gaia.cs.umass.edu` 所屬網域`umass.edu`的 Type NS 記錄，例如: (`umass.edu`, `dns.umass.edu`, NS)。
- 承上，該 edu TLD 伺服器也會持有一筆`dns.umass.edu` 的 Type A 記錄。

DNS 訊息格式

- DNS 查詢和回覆的格式相同。
- DNS 訊息開頭的 12 個位元組為標頭區段(header section) :
  - 標頭區段的第一個欄位是 16 位元的數字識別碼，一對 DNS 請求和回覆有相同的識別碼。
  - 第二個欄位是旗標，其中包含數個位元:
    - 1 位元的查詢/回覆旗標，標記這則 DNS 訊息是查詢(0)還是回覆(1)
    - 1 位元的官方旗標，如果該台伺服器是所查詢名稱的官方伺服器，則在回覆訊息中設定。
    - 1 位元的遞迴需求旗標，客戶端可以設定，讓 DNS 伺服器在沒有相關紀錄時進行遞迴式查詢。
    - 1 位元的遞迴可用欄位，如果 DNS 伺服器支援遞迴式查詢，便會在回覆訊息中設定。
  - 接下來有四個數量欄位會指出四種資料出現在資料區段的數量。
- 詢問區段(question section) 存放目前正在查詢的相關資訊，包含:
  - 正在查詢的名稱
  - RR 的種類，例如 Type A, Type MX
- 答覆區段(answer section) 存放來自於 DNS 伺服器的回覆，存放的都是與一開始的查詢名稱相關的資源紀錄:
  - 每筆資源紀錄(RR) 都包含 Name，Value，Type，TTL 欄位。
  - 如果有多個重複的網站伺服器的話，一個主機名稱可能有多個 IP 位址，因此答覆區段可能包含多筆 RR。
- 官方區段(authority section)
  - 其他官方伺服器的紀錄。
- 附加區段(additional section)
  - 其他有用的紀錄，例如 MX 查詢的回覆訊息中，可能會多帶一筆 Type A 紀錄，提供該郵件伺服器的正規主機名稱的 IP 位址。

使用 nslookup

- 大多數 Windows 和 UNIX 系統都有這個指令，可以發送 DNS 查詢給任意一台 DNS 伺服器(根，TLD，官方)。

在 DNS 資料庫加入紀錄

- 假設我們想註冊網域 `networkutopia.com`，可以找一家網域名稱註冊商(registrar) 幫忙，他會驗證網域名稱的唯一性，將網域名稱輸入資料庫，並收取費用。
- Internet Corporation for Assigned Names and Numbers (ICANN) 核可了許多不同的註冊商，完整清單在這裡查看:
  - https://www.icann.org/en/contracted-parties/accredited-registrars/list-of-accredited-registrars?page=1
- 註冊網域時，需要提供主要和次要的官方 DNS 伺服器的名稱及 IP 位址，例如:
  - 主要: dns1.networkutopia.com，212.212.212.1
  - 次要: dns2.networkutopia.com，212.212.212.2
- 接著註冊商會確保這兩台官方 DNS 伺服器的一筆 Type NS 和一筆 Type A 紀錄被加到 TLD com 伺服器，例如針對主要的那台官方伺服器，會增加:
  - (networkutopia.com, dns1.networkutopia.com, NS)
  - (dns1.networkutopia.com, 212.212.212.1, A)
- 接著我們必須確認網站伺服器的 Type A 紀錄和郵件伺服器的 Type MX 紀錄都已經輸入到官方 DNS 伺服器。
- 假設有一位訪客，打開了 www.networkutopia.com，DNS 查詢流程如下:
  - 主機送出一筆 DNS 查詢給區域 DNS 伺服器。
  - 區域 DNS 伺服器送出一筆 DNS 查詢給 TLD com 伺服器，得到了一筆 Type NS 和一筆 Type A 紀錄。(如果區域伺服器沒有快取，需要先送出一筆查詢給根伺服器)
  - 區域 DNS 伺服器送出一筆 DNS 查詢給官方伺服器，得到一筆 Type A 紀錄，其中包含網站伺服器的 IP 位址。
  - 區域 DNS 伺服器將網站伺服器的 IP 位址回傳給主機，主機就可以透過 TCP 連線到該 IP 位址，並送出 HTTP 請求。

DNS 的弱點

- 針對 DNS 伺服器的頻寬滿載攻擊。
  - 針對根伺服器發送 ICMP ping 訊息。損失少，封包過濾器擋住 ICMP ping 訊息，且大多數區域伺服器都有快取。
  - 針對頂級域名伺服器發送大量 DNS 查詢。約一天時間各家網站受到干擾。
- 中間人攻擊 (man-in-the-middle attack)
  - 攻擊者攔截主機的查詢，並給予虛假的回應。
- DNS 快取汙染攻擊(DNS poisoning attack)
  - 攻擊者向 DNS 伺服器發送虛假回應，讓 DNS 伺服器將其加入快取。

## 2.5 點對點檔案分送

![檔案傳布問題示意圖：伺服器以 us 上傳檔案 F，N 個對等點各自以 u 上傳、以 d 下載，全部透過網際網路相連](images/ch02/file-distribution.svg)

- 假設:
  - 伺服器與對等點 (peer) 都是透過連線連結連接到網際網路。
  - 伺服器的連線連結上傳速率 us，其他對等點的連線連結上傳速率為 ui，下載速率 di。
  - 想傳布的檔案大小 F 位元。
  - 想取得該檔案的對等點數量為 N。
  - 假設網際網路核心有充足的頻寬，瓶頸都在網路連線。
- 傳布時間(distribution time) = N 個對等點都收到這檔案的時間。
- 客戶端-伺服端架構的傳布時間記為 Dcs
  - 伺服器總共要上傳 NF 位元，因此 Dcs ≥ (NF/us)。
  - 將下載速率最低的對等點的速率記為 dmin，因此 Dcs ≥ F/dmin
  - 合併後得到 Dcs ≥ max {NF/us, F/dmin}
  - 當 N 增加，伺服器要上傳更多位元，NF/us 越大，最後 Dcs 就等於 NF/us。
  - 因此客戶端-伺服端架構的傳布時間隨 N 線性增加。
- P2P 架構的傳布時間記為 Dp2p
  - 在簡化的情況，伺服器將檔案的其中一個位元送入連線連結之後，對等點會幫忙傳布該位元，因此伺服器最少只需上傳 F 位元，得到 Dp2p ≥ F/us
  - 跟客戶端-伺服端架構相同，要等下載速率最慢的對等點完成下載，因此 Dp2p ≥ F/dmin
  - 伺服器和 N 個對等點總共要上傳 NF 位元，總上傳速率為 Utotal = us+u1+u2+…+uN，因此 Dp2p ≥ NF/Utotal
  - 合併後得到 Dp2p ≥ max {F/us, F/dmin, NF/Utotal}
  - 當 N 增加，伺服器和對等點可以幫忙上傳這些 NF 位元，NF/Utotal 是一條相當平緩的線。
  - P2P 架構的應用具有自我擴充性，用戶是這些位元的消費者，同時也是轉手傳布者。

![P2P 架構與客戶端－伺服端架構的傳布時間：客戶端－伺服端隨 N 線性增加，P2P 則逐漸趨於平緩](images/ch02/distribution-time.svg)

BitTorrent

- 一種熱門的檔案傳布 P2P 協定。
