from flask import Flask, request

app = Flask(__name__)
# __name__ 是一個 Python 內建變數，代表目前的模組名稱。Flask 需要這個資訊來定位資源檔案（如模板或靜態檔案）的路徑
#Flask 會根據你傳入的 __name__（即模組名稱）去反查該檔案所在的絕對路徑，並將這個路徑設為應用程式的 Root Path（根目錄）
#確認了根目錄，Flask 就會預設去根目錄下的特定子資料夾找資源：
#HTML 模板：預設去根目錄下的 /templates 資料夾找 。
#靜態檔案（CSS/JS/圖片）：預設去根目錄下的 /static 資料夾找 

@app.route("/") #這是一個裝飾器 (Decorator)，用來設定路由 (Route)。
# 它告訴 Flask：當使用者連線到網站的根目錄（即 "/"，例如 http://localhost:5000/）時，請執行下面這個函式
#裝飾器 (@...) 必須寫在它要影響的函式(Function)正上方

def home(): # 定義一個名為 home 的函式，用來處理上述路由的請求。函式名稱可以自訂，但不能與其他 View 函式重複
    print(request.args)  # 例如 ImmutableMultiDict([('a', '1'), ('b', '2')])
    # request.args 是一個字典物件，包含 URL 中的查詢參數 (Query String)。
    # 例如網址是 /?name=vivi，這裡就會印出 {'name': 'vivi'} 到終端機（Docker logs）
    # 這行主要用於開發時除錯，讓你看見後端收到了什麼資料。
    return "<h1>hello world</h1>"

if __name__ == "__main__":
# 用來檢查這個檔案是被直接執行（如app.py），還是被當作模組 import 到其他程式中。
# 只有在直接執行時，下面的 app.run() 才會被啟動

    app.run(host="0.0.0.0", port=5000)
#0.0.0.0（允許所有來源）
#如果把app.run(host='0.0.0.0') 改成 127.0.0.1會連不進去，雖然容器已經跑起來 
#Docker 的運作原理是透過轉發流量。如果你的 Flask 程式在容器內只聽 127.0.0.1（容器內部的 Localhost），
#那麼 Docker 的轉發機制（從外部/Gateway 進來的流量）會被視為「外部連線」而被拒絕 。