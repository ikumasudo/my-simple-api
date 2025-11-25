from fastapi import FastAPI
from datetime import datetime

# FastAPIのインスタンスを作成
app = FastAPI()

# ルートURL ("/") へのGETリクエストを処理する関数を定義
@app.get("/")
async def root():
    """
    ルートエンドポイント。Hello Worldメッセージを返す。
    """
    return {"message": "Hello, World"}

# "/now" へのGETリクエストを処理して現在時刻を返す
@app.get("/now")
async def get_current_time():
    """
    現在時刻を返すエンドポイント。
    ISO 8601形式の現在時刻をUTCで返す。
    """
    return {"timestamp": datetime.utcnow().isoformat()}