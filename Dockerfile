FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000
CMD ["python", "app.py"]
"""
為什麼Dockerfile的設定檔要跟docker-compose.yml的設定檔分開?

Dockerfile 是「食譜」：它定義這道菜怎麼做（加什麼料、煮多久、怎麼擺盤）。它的產出是一個「映像檔 (Image)」。

docker-compose.yml 是「套餐菜單」：它定義怎麼吃這道菜（要上幾份、搭配什麼飲料、坐在哪一桌）。它的產出是一組「執行中的容器 (Containers)」。

為什麼要分開？
因為關注點分離 (Separation of Concerns)。

特性	Dockerfile (製作) |	docker-compose.yml (執行)
負責階段	Build Time (建置期)  |	Run Time (執行期)
定義內容	作業系統、安裝套件、程式碼複製、編譯  |	Port 對應、Volume 掛載、網路連線、環境變數
可變性	不可變。映像檔一旦 build 好，裡面的檔案就固定了。   | 	可變。你可以在不同環境（開發/測試/正式）用不同的 compose 檔來跑同一個映像檔。
例子	RUN pip install Flask (安裝 Flask)  |	ports: - "5000:5000" (決定開在哪個 Port)
實際情境：為什麼這很重要？
想像你寫好了一個 App，打包成 Docker Image 後：

你自己用：你想開在 port 5000。

同事用：他的 port 5000 被佔用了，他想開在 8080。

上線用：伺服器需要開在 80，而且要連線到正式的資料庫。

如果這些設定都寫死在 Dockerfile 裡，你就得為每個人、每個環境重新 build 三個不同的映像檔，這非常沒效率。

正確做法是：

用 Dockerfile 製作一個標準的映像檔（內容物大家都一樣）。

用 docker-compose.yml 依照當下的需求去設定「怎麼跑」（改 Port、改資料庫連線），而不需要重新 build 映像檔 。
​

所以，Dockerfile 管的是程式碼與環境，docker-compose.yml 管的是部署與組態。
"""